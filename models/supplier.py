from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship
from pydantic import field_validator
import re

class Supplier(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(unique=True, index=True)
    contact_person: str
    email: str = Field(unique=True, index=True)
    phone: str
    is_active: bool = Field(default=True)
    
    products: List["Product"] = Relationship(back_populates="supplier")

class SupplierCreate(SQLModel):
    name: str = Field(min_length=2, max_length=100)
    contact_person: str = Field(min_length=2, max_length=100)
    email: str
    phone: str
    is_active: bool = Field(default=True)
    
    @field_validator("email")
    def validate_email(cls, v):
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(pattern, v):
            raise ValueError("Invalid email format")
        return v
    
    @field_validator("phone")
    def validate_phone(cls, v):
        clean_phone = re.sub(r'[\s\-\(\)]', '', v)
        if not re.match(r'^(0|\+254|254)[0-9]{9}$', clean_phone):
            raise ValueError("Phone number must be a valid Kenyan phone number (e.g., 0712345678)")
        return v