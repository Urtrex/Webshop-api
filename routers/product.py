from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


class Product(BaseModel):
    product_name: str
    price: float


products = {
    1: product(product_name="Laptop", price=999.99),
    2: product(product_name="Monitor", price=249.95),
    3: product(product_name="Keyboard", price=79.99),
}


@router.get("")
def get_products():
    return products


@router.get("/{product_id}")
def get_product(product_id: int):
    return products.get(product_id)


@router.post("/{product_id}", status_code=201)
def create_product(product_id: int, product: Product):
    products[product_id] = product

    return {
        "message": "Product added",
        "product_id": product_id,
        "product": product
    }
