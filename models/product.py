from typing import Optional
from datetime import datetime
import re
from sqlmodel import SQLModel, Field, Relationship
from pydantic import field_validator

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .supplier import Supplier

class Product(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    description: str
    brand: str = Field(index=True)
    category: str = Field(index=True)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)
    warranty_months: int = Field(ge=0)
    sku: str = Field(unique=True, index=True)
    supplier_id: Optional[int] = Field(default=None, foreign_key="supplier.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    supplier: Optional["Supplier"] = Relationship(back_populates="products")

class ProductCreate(SQLModel):
    name: str = Field(min_length=2, max_length=100)
    description: str = Field(min_length=10, max_length=500)
    brand: str
    category: str
    price: float = Field(gt=0, le=1000000)
    stock: int = Field(ge=0, le=100000)
    warranty_months: int = Field(ge=0)
    sku: str
    supplier_id: Optional[int] = None

    @field_validator("name")
    def validate_name(cls, v):
        if not v or not v[0].isupper():
            raise ValueError("Name must start with a capital letter")
        if re.search(r'[^a-zA-Z0-9\s-]', v):
            raise ValueError("Name cannot contain special characters (except spaces and hyphens)")
        if not re.search(r'[a-zA-Z]', v):
            raise ValueError("Name must contain at least one alphabetic character")
        return v

    @field_validator("brand")
    def validate_brand(cls, v):
        allowed_brands = ["HP", "Dell", "Lenovo", "Apple", "Samsung", 
                         "Intel", "AMD", "Corsair", "Logitech", "Other"]
        for brand in allowed_brands:
            if v.lower() == brand.lower():
                return brand
        raise ValueError(f"Brand must be one of: {', '.join(allowed_brands)}")

    @field_validator("category")
    def validate_category(cls, v):
        allowed_categories = ["Laptops", "Monitors", "Storage", "Processors", 
                             "Memory", "Keyboards", "Mice", "Accessories"]
        for category in allowed_categories:
            if v.lower() == category.lower():
                return category
        raise ValueError(f"Category must be one of: {', '.join(allowed_categories)}")

    @field_validator("price")
    def validate_price(cls, v):
        if len(str(v).split('.')[-1]) > 2:
            raise ValueError("Price must have at most 2 decimal places")
        if v < 100:
            raise ValueError("Price must be at least 100 KSh")
        if v > 500000:
            raise ValueError("Price cannot exceed 500,000 KSh")
        return round(v, 2)

    @field_validator("sku")
    def validate_sku(cls, v):
        category_abbr = {
            "Laptops": "LAP", "Monitors": "MON", "Storage": "STO",
            "Processors": "PRO", "Memory": "MEM", "Keyboards": "KEY",
            "Mice": "MOU", "Accessories": "ACC"
        }
        pattern = r'^[A-Z]{3,4}-[A-Z]{2,4}-[0-9]{4}$'
        if not re.match(pattern, v):
            raise ValueError("SKU must follow format: CAT-BRAND-XXXX (e.g., LAP-HP-0001)")
        category_part = v.split('-')[0]
        if category_part not in category_abbr.values():
            raise ValueError(f"Category abbreviation must be one of: {', '.join(category_abbr.values())}")
        return v

    @field_validator("warranty_months")
    def validate_warranty(cls, v, info):
        if v < 0 or v > 36:
            raise ValueError("Warranty must be between 0 and 36 months")
        price = info.data.get('price')
        if price and price > 50000 and v < 12:
            raise ValueError("Products costing over 50,000 KSh must have at least 12 months warranty")
        return v