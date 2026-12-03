from pydantic import BaseModel
from fastapi import APIRouter

router = APIRouter(
    prefix="/product",
    tags=["Product"]
)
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
@router.get("/products")
def get_products():
    return Products

@router.post("/products/{product_id}")
def create_product(product_id: int, product: Product):
    products[product_id] = product
    return {"message": "Product added", "product": product}

@router.get("/products/{product_id}")
def get_product(product_id: int):
    return products.get(product_id)

@router.delete("/products/{product_id}")
def delete_product(product_id: int):
    if product_id in products:
        deleted_product = products.pop(product_id)
        return {"message": "Product deleted", "product": deleted_product}
    return {"message": "Product not found"}