from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from database import SessionLocal, engine, Base
from database_models import Product
from schemas import ProductCreate, ProductResponse

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],

)

# Create tables
Base.metadata.create_all(bind=engine)


# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Home Route
@app.get("/")
def greet():
    return {"message": "Welcome to the world of Python programming!"}


# Initialize Database
def init_db():
    db = SessionLocal()

    exists = db.query(Product).first()

    if exists:
        db.close()
        return

    products = [
        Product(name="Laptop", description="A high-performance laptop", price=999.99, quantity=10),
        Product(name="Smartphone", description="A powerful smartphone", price=499.99, quantity=20),
        Product(name="Headphones", description="Noise-cancelling headphones", price=199.99, quantity=15),
    ]

    db.add_all(products)
    db.commit()
    db.close()


init_db()


# Get All Products
@app.get("/products", response_model=list[ProductResponse])
def get_all_products(db: Session = Depends(get_db)):

    return db.query(Product).all()


# Get Product By ID
@app.get("/product/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):

    product = db.query(Product).filter(Product.id == id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product


# Create Product
@app.post("/products", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):

    db_product = Product(
        name=product.name,
        description=product.description,
        price=product.price,
        quantity=product.quantity
    )

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product


    db.add(product)
    db.commit()
    db.refresh(product)

    return {
        "message": "Product created successfully",
        "product": product
    }


# Update Product
@app.put("/products/{id}", response_model=ProductResponse)
def update_product(id: int, product: ProductCreate, db: Session = Depends(get_db)):

    db_product = db.query(Product).filter(Product.id == id).first()

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    db_product.name = product.name
    db_product.description = product.description
    db_product.price = product.price
    db_product.quantity = product.quantity

    db.commit()
    db.refresh(db_product)

    return db_product


    product = db.query(Product).filter(Product.id == id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    product.name = updated_product.name
    product.description = updated_product.description
    product.price = updated_product.price
    product.quantity = updated_product.quantity

    db.commit()
    db.refresh(product)

    return {
        "message": "Product updated successfully",
        "product": product
    }


# Delete Product
@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):

    product = db.query(Product).filter(Product.id == id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()

    return {
        "message": "Product deleted successfully",
        "product": product
    }
