from models.product import ProductCreate

def test_valid_product():
    valid_product = {
        "name": "Dell XPS 15 Laptop",
        "description": "Premium laptop with Intel i7 processor, 16GB RAM, 512GB SSD",
        "brand": "Dell",
        "category": "Laptops",
        "price": 185000,
        "stock": 15,
        "warranty_months": 24,
        "sku": "LAP-DEL-0001"
    }
    
    try:
        product = ProductCreate(**valid_product)
        print("✅ VALID PRODUCT: PASSED")
        print(f"   Brand: {product.brand}")
        print(f"   Category: {product.category}")
        print(f"   Price: {product.price}")
    except Exception as e:
        print(f"❌ VALID PRODUCT: FAILED - {e}")

def test_invalid_product():
    invalid_product = {
        "name": "dell xps 15",
        "description": "Good laptop",
        "brand": "DELL",
        "category": "Laptops",
        "price": 185000.123,
        "stock": -5,
        "warranty_months": 48,
        "sku": "LAP-DEL-0001"
    }
    
    try:
        product = ProductCreate(**invalid_product)
        print("❌ INVALID PRODUCT: FAILED - Should have failed but passed!")
    except Exception as e:
        print("✅ INVALID PRODUCT: PASSED")
        print(f"   Error: {e}")

if __name__ == "__main__":
    print("=" * 50)
    print("PRODUCT VALIDATION TESTS")
    print("=" * 50)
    test_valid_product()
    print()
    test_invalid_product()