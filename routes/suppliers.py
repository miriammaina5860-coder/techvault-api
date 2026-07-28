from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from datetime import datetime
import logging

from models.supplier import Supplier, SupplierCreate
from database import get_session

router = APIRouter(prefix="/suppliers", tags=["suppliers"])
logger = logging.getLogger(__name__)

@router.post("/", status_code=201)
async def create_supplier(
    supplier: SupplierCreate,
    session: Session = Depends(get_session)
):
    db_supplier = Supplier(**supplier.model_dump())
    session.add(db_supplier)
    session.commit()
    session.refresh(db_supplier)
    return db_supplier

@router.get("/")
async def get_suppliers(
    skip: int = 0,
    limit: int = 100,
    session: Session = Depends(get_session)
):
    suppliers = session.exec(select(Supplier).offset(skip).limit(limit)).all()
    return suppliers

@router.get("/{supplier_id}")
async def get_supplier(
    supplier_id: int,
    session: Session = Depends(get_session)
):
    supplier = session.get(Supplier, supplier_id)
    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")
    return supplier