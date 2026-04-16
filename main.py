from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas

# Database tables create karne ke liye
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# DB Session Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"message": "Hello to FastAPI 🚀"}

# --- 1. GET ALL  ---
@app.get("/products", response_model=list[schemas.Product])
def get_all_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()

# --- 2. GET BY ID ---
@app.get("/product/{id}", response_model=schemas.Product)
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

# --- 3. POST ---
@app.post("/product", response_model=schemas.Product)
def add_product(product: schemas.Product, db: Session = Depends(get_db)):
    db_exists = db.query(models.Product).filter(models.Product.id == product.id).first()
    if db_exists:
        raise HTTPException(status_code=400, detail="Product already exists")

    #-----Data Writer-----
    new_product = models.Product(
        id=product.id,
        name=product.name,
        price=product.price,
        description=product.description,
        quantity=product.quantity
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

# --- 4. PUT ---
@app.put("/product/{id}", response_model=schemas.Product)
def update_product(id: int, updated_product: schemas.Product, db: Session = Depends(get_db)):
    db_product = db.query(models.Product).filter(models.Product.id == id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db_product.name = updated_product.name
    db_product.price = updated_product.price
    db_product.description = updated_product.description
    db_product.quantity = updated_product.quantity
    
    db.commit()
    db.refresh(db_product)
    return db_product

# --- 5. DELETE ---
@app.delete("/product/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(models.Product).filter(models.Product.id == id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db.delete(db_product)
    db.commit()
    return {"message": "Product deleted successfully from Database"}

print("Database connected and all CRUD operations ready!")