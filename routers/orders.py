from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from routers.customer import customers
from routers.product import products


router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


class Order(BaseModel):
    customer_id: int
    product_id: int
    quantity: int = Field(gt=0)


orders = {
    1: Order(customer_id=1, product_id=1, quantity=1),
    2: Order(customer_id=2, product_id=2, quantity=2),
    3: Order(customer_id=3, product_id=3, quantity=1),
}


@router.get("")
def get_orders():
    order_list = {}

    for order_id, order in orders.items():
        customer = customers.get(order.customer_id)
        product = products.get(order.product_id)

        order_list[order_id] = {
            "order_id": order_id,
            "customer_id": order.customer_id,
            "customer": customer,
            "product_id": order.product_id,
            "product": product,
            "quantity": order.quantity,
            "total_price": (
                round(product.price * order.quantity, 2)
                if product is not None
                else None
            )
        }

    return order_list


@router.get("/{order_id}")
def get_order(order_id: int):
    order = orders.get(order_id)

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    customer = customers.get(order.customer_id)
    product = products.get(order.product_id)

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer belonging to this order was not found"
        )

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product belonging to this order was not found"
        )

    return {
        "order_id": order_id,
        "customer_id": order.customer_id,
        "customer": customer,
        "product_id": order.product_id,
        "product": product,
        "quantity": order.quantity,
        "total_price": round(product.price * order.quantity, 2)
    }


@router.post("/{order_id}", status_code=201)
def create_order(order_id: int, order: Order):
    if order_id in orders:
        raise HTTPException(
            status_code=409,
            detail="Order ID already exists"
        )

    if order.customer_id not in customers:
        raise HTTPException(
            status_code=404,
            detail="Customer ID does not exist"
        )

    if order.product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product ID does not exist"
        )

    orders[order_id] = order

    customer = customers[order.customer_id]
    product = products[order.product_id]

    return {
        "message": "Order created",
        "order_id": order_id,
        "customer": customer,
        "product": product,
        "quantity": order.quantity,
        "total_price": round(product.price * order.quantity, 2)
    }


@router.delete("/{order_id}")
def delete_order(order_id: int):
    if order_id not in orders:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    deleted_order = orders.pop(order_id)

    return {
        "message": "Order deleted",
        "order": deleted_order
    }