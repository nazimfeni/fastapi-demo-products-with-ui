
from fastapi import FastAPI

from models import Product

from database import Session

app = FastAPI()

@app.get("/")
def greet():    
      return "Welcome to the world of Python programming!"

products = [
   Product(id=1, name="Laptop", description="A high-performance laptop", price=999.99, quantity=10),
   Product(id=2, name="Smartphone", description="A powerful smartphone", price=499.99, quantity=20),
   Product(id=3, name="Headphones", description="Noise-cancelling headphones", price=199.99, quantity=15)

]      


@app.get("/products")
def get_all_products():
    return products


@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product
    return {"message": "Product not found"}


@app.post("/product")
def create_product(product: Product):
    db=Session()
    db.query(Product).filter(Product.id==product.id).first()
    products.append(product)
    return {"message": "Product created successfully", "product": product}    


@app.put("/product/{id}")
def update_product(id: int, product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return {"message": "Product updated successfully", "product": product}

@app.delete("/product/{id}")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            deleted_product = products.pop(i)
            return {"message": "Product deleted successfully", "product": deleted_product}
    return {"message": "Product not found"}

