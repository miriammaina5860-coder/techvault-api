from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import List
from datetime import datetime
import logging

from models.product import Product, ProductCreate
from database import get_session

router = APIRouter(prefix="/products", tags=["products"])
logger = logging.getLogger(__name__)

from sqlmodel import SQLModel, Field

class BulkUpdateRequest(SQLModel):
    category: str
    discount_percent: float = Field(gt=0, le=100)

class StockAdjustment(SQLModel):
    product_id: int
    quantity_to_add: int = Field(gt=0)

@router.post("/", status_code=201)
async def create_product(
    product: ProductCreate,
    session: Session = Depends(get_session)
):
    db_product = Product(**product.model_dump())
    session.add(db_product)
    session.commit()
    session.refresh(db_product)
    return db_product

@router.get("/")
async def get_products(
    skip: int = 0,
    limit: int = 100,
    session: Session = Depends(get_session)
):
    products = session.exec(select(Product).offset(skip).limit(limit)).all()
    return products

@router.get("/{product_id}")
async def get_product(
    product_id: int,
    session: Session = Depends(get_session)
):
    product = session.get(Product, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.delete("/{product_id}")
async def delete_product(
    product_id: int,
    session: Session = Depends(get_session)
):
    product = session.get(Product, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    session.delete(product)
    session.commit()
    return {"message": f"Product {product_id} deleted"}

@router.patch("/bulk-update")
async def bulk_update_products(
    update_data: BulkUpdateRequest,
    session: Session = Depends(get_session)
):
    statement = select(Product).where(Product.category == update_data.category)
    products = session.exec(statement).all()
    
    if not products:
        raise HTTPException(status_code=404, detail=f"No products found in category: {update_data.category}")
    
    updated_count = 0
    skipped_count = 0
    skipped_products = []
    
    for product in products:
        new_price = product.price * (1 - update_data.discount_percent / 100)
        
        if new_price < 100:
            skipped_count += 1
            skipped_products.append({
                "id": product.id,
                "name": product.name,
                "current_price": product.price,
                "new_price": round(new_price, 2),
                "reason": "Would fall below minimum price of 100 KSh"
            })
            continue
        
        product.price = round(new_price, 2)
        product.updated_at = datetime.utcnow()
        updated_count += 1
    
    session.commit()
    
    return {
        "success": True,
        "message": f"Updated {updated_count} products in category '{update_data.category}'",
        "updated_count": updated_count,
        "skipped_count": skipped_count,
        "skipped_products": skipped_products,
        "timestamp": datetime.now().isoformat()
    }

@router.patch("/adjust-stock")
async def adjust_stock(
    adjustments: List[StockAdjustment],
    session: Session = Depends(get_session)
):
    results = []
    success_count = 0
    failure_count = 0
    
    for adjustment in adjustments:
        product = session.get(Product, adjustment.product_id)
        if not product:
            results.append({
                "product_id": adjustment.product_id,
                "success": False,
                "message": f"Product with ID {adjustment.product_id} not found"
            })
            failure_count += 1
            continue
        
        old_stock = product.stock
        new_stock = old_stock + adjustment.quantity_to_add
        
        if new_stock > 5000:
            results.append({
                "product_id": adjustment.product_id,
                "success": False,
                "message": f"Stock would exceed 5,000 units",
                "old_stock": old_stock
            })
            failure_count += 1
            continue
        
        product.stock = new_stock
        product.updated_at = datetime.utcnow()
        success_count += 1
        
        results.append({
            "product_id": adjustment.product_id,
            "success": True,
            "message": "Stock updated successfully",
            "old_stock": old_stock,
            "new_stock": new_stock
        })
    
    session.commit()
    
    return {
        "success": True,
        "message": f"Processed {len(adjustments)} adjustments",
        "success_count": success_count,
        "failure_count": failure_count,
        "results": results,
        "timestamp": datetime.now().isoformat()
    }