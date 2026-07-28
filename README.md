Name:    Miriam Maina 

Reg no: C027-01-2633/2024



TechVault API



TechVault is a Nairobi-based electronics retailer specializing in computer components and gadgets. This API manages their inventory system.



Features



\- ✅ Product management with validation

\- ✅ Supplier management with email/phone validation

\- ✅ Bulk price updates by category

\- ✅ Stock adjustment for multiple products

\- ✅ Global exception handlers with consistent error responses



Validation Rules



Product Validation

Name: Must start with capital letter, no special characters

Brand: Must be from allowed list (HP, Dell, Apple, etc.)

Category: Must be from allowed categories

Price: Must be between 100 KSh and 500,000 KSh, max 2 decimals

SKU: Format CAT-BRAND-XXXX (e.g., LAP-HP-0001)

Warranty: 0-36 months, min 12 months if price > 50,000 KSh



&#x20;Supplier Validation

Email: Valid email format

Phone: Valid Kenyan phone number (0712345678 format)



Endpoints



Products

| Method | Endpoint | Description |

|--------|----------|-------------|

| POST | `/products/` | Create a product |

| GET | `/products/` | Get all products |

| GET | `/products/{id}` | Get a product by ID |

| DELETE | `/products/{id}` | Delete a product |

| PATCH | `/products/bulk-update` | Apply discount to category |

| PATCH | `/products/adjust-stock` | Adjust stock for multiple products |



Suppliers

| Method | Endpoint | Description |

|--------|----------|-------------|

| POST | `/suppliers/` | Create a supplier |

| GET | `/suppliers/` | Get all suppliers |

| GET | `/suppliers/{id}` | Get a supplier by ID |



Tech Stack



\- \*\*FastAPI\*\* - Web framework

\- \*\*SQLModel\*\* - ORM for database

\- \*\*Pydantic\*\* - Data validation

\- \*\*SQLite\*\* - Database



Setup



```bash

Clone repository

git clone https://github.com/miriammain5860-coder/techvault-api.git



Create virtual environment

python -m venv teaching-2026



Activate it

Windows:

teaching-2026\\Scripts\\activate



Install dependencies

pip install fastapi uvicorn sqlmodel pydantic



Run the server

uvicorn main:app --reload

