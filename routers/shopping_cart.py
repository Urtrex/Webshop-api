from routers.customer import customers
from routers.product import products
from pydantic import BaseModel
from fastapi import APIRouter, HTTPException

router = APIRouter(
    prefix="/shopping-cart",
    tags=["Shopping Cart"]
)


class CartItem(BaseModel):
    customer_id: int
    product_id: int
    quantity: int


shopping_cart = {
    1: CartItem(customer_id=1, product_id=1, quantity=1),
    2: CartItem(customer_id=2, product_id=3, quantity=2),
    3: CartItem(customer_id=4, product_id=5, quantity=1),
}


@router.get("/")
def get_cart_items():
    return shopping_cart


@router.get("/{cart_item_id}")
def get_cart_item(cart_item_id: int):
    cart_item = shopping_cart.get(cart_item_id)

    if cart_item is None:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    return cart_item


@router.post("/{cart_item_id}", status_code=201)
def create_cart_item(cart_item_id: int, cart_item: CartItem):
    if cart_item_id in shopping_cart:
        raise HTTPException(
            status_code=409,
            detail="Cart item ID already exists"
        )

    if cart_item.customer_id not in customers:
        raise HTTPException(
            status_code=404,
            detail="Customer ID does not exist"
        )

    if cart_item.product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product ID does not exist"
        )

    shopping_cart[cart_item_id] = cart_item

    return {
        "message": "Product added to shopping cart",
        "cart_item_id": cart_item_id,
        "customer": customers[cart_item.customer_id],
        "product": products[cart_item.product_id],
        "quantity": cart_item.quantity
    }


@router.put("/{cart_item_id}")
def update_cart_item(cart_item_id: int, cart_item: CartItem):
    if cart_item_id not in shopping_cart:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    if cart_item.quantity < 1:
        raise HTTPException(
            status_code=400,
            detail="Quantity must be at least 1"
        )

    shopping_cart[cart_item_id] = cart_item

    return {
        "message": "Shopping cart updated",
        "cart_item": cart_item
    }


@router.delete("/{cart_item_id}")
def delete_cart_item(cart_item_id: int):
    if cart_item_id not in shopping_cart:
        raise