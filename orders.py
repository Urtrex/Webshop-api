from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Order(BaseModel):
    customer: str
    product: str


orders = {
    1: Order(customer="Yunus", product="apple"),
    2: Order(customer="Merijn", product="melk"),
    3: Order(customer="Keyboard", product="brood"),
}

@app.get("/orders")
def get_orders():
    return orders

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    return orders.get(order_id, "Order not found")

@app.post("/orders")
def create_order(order_id, order: Order):
    orders[order_id] = order
    return 201