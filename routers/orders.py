from pydantic import BaseModel
from fastapi import APIRouter

router = APIRouter(
    prefix="/orders",
    tags=["Order"]
)


class Order(BaseModel):
    customer_id: int
    product_id: int
    quantity: int


orders = {
    1: Order(customer="Yunus", product="apple"),
    2: Order(customer="Merijn", product="melk"),
    3: Order(customer="Keyboard", product="brood"),
}

@router.get("")
def get_orders():
    return orders

@router.get("{order_id}")
def get_order(order_id: int):
    return orders.get(order_id, "Order not found")

