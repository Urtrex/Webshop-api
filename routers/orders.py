from pydantic import BaseModel
from fastapi import APIRouter

router = APIRouter(
    prefix="/orders",
    tags=["Order"]
)


class Order(BaseModel):
    customer: str
    product: str


orders = {
    1: Order(customer="Yunus", product="apple"),
    2: Order(customer="Merijn", product="melk"),
    3: Order(customer="Keyboard", product="brood"),
}

@router.get("/orders")
def get_orders():
    return orders

@router.get("/orders/{order_id}")
def get_order(order_id: int):
    return orders.get(order_id, "Order not found")

@router.post("/orders")
def create_order(order_id, order: Order):
    orders[order_id] = order
    return 201