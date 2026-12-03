from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class Product(BaseModel):
    product_name: str
    price: float


Products = {
    1: Product(product_name="Laptop", price=999.99),
    2: Product(product_name="Monitor", price=249.95),
    3: Product(product_name="Keyboard", price=79.99),
    4: Product(product_name="Mouse", price=39.99),
    5: Product(product_name="Headset", price=89.99),
    6: Product(product_name="Webcam", price=59.99),
    7: Product(product_name="USB Hub", price=24.99),
    8: Product(product_name="Desk Lamp", price=34.99),
    9: Product(product_name="External SSD", price=129.99),
    10: Product(product_name="Office Chair", price=299.99),
}
@app.get("/products")
def get_products():
    return Products