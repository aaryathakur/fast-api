from database import SessionLocal
import models

def seed_products():
    db = SessionLocal()
    
    # Aapka diya hua data
    data_to_insert = [
        { "id": 1, "name": "Laptop", "price": 85000, "description": "High performance laptop", "quantity": 10 },
        { "id": 2, "name": "Smartphone", "price": 45000, "description": "Latest Android smartphone", "quantity": 20 },
        { "id": 3, "name": "Headphones", "price": 3000, "description": "Noise cancelling headphones", "quantity": 15 },
        { "id": 4, "name": "Smartwatch", "price": 7000, "description": "Fitness tracking smartwatch", "quantity": 8 }
    ]

    try:
        for item in data_to_insert:
            # Check karein ki kya ye ID pehle se hai (taaki error na aaye)
            existing = db.query(models.Product).filter(models.Product.id == item["id"]).first()
            
            if not existing:
                # Dictionary data ko SQLAlchemy model mein convert karna
                new_product = models.Product(
                    id=item["id"],
                    name=item["name"],
                    price=item["price"],
                    description=item["description"],
                    quantity=item["quantity"]
                )
                db.add(new_product)
        
        db.commit() # Database mein permanently save karein
        print("Mubarak ho! Data successfully insert ho gaya hai. 🚀")
        
    except Exception as e:
        print(f"Kuch galat ho gaya: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_products()