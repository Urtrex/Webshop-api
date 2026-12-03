from routers.orders import orders
from pydantic import BaseModel
from fastapi import APIRouter, HTTPException

router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)


class Payment(BaseModel):
    order_id: int
    amount: float
    payment_method: str
    status: str


payments = {
    1: Payment(
        order_id=1,
        amount=999.99,
        payment_method="iDEAL",
        status="completed"
    ),
    2: Payment(
        order_id=2,
        amount=249.95,
        payment_method="Creditcard",
        status="pending"
    ),
    3: Payment(
        order_id=3,
        amount=79.99,
        payment_method="PayPal",
        status="failed"
    ),
}


@router.get("")
def get_payments():
    return payments


@router.get("/{payment_id}")
def get_payment(payment_id: int):
    payment = payments.get(payment_id)

    if payment is None:
        raise HTTPException(
            status_code=404,
            detail="Payment not found"
        )

    return payment


@router.post("/{payment_id}", status_code=201)
def create_payment(payment_id: int, payment: Payment):
    if payment_id in payments:
        raise HTTPException(
            status_code=409,
            detail="Payment ID already exists"
        )

    if payment.order_id not in orders:
        raise HTTPException(
            status_code=404,
            detail="Order ID does not exist"
        )

    if payment.amount <= 0:
        raise HTTPException(
            status_code=400,
            detail="Payment amount must be greater than 0"
        )

    payments[payment_id] = payment

    return {
        "message": "Payment created",
        "payment_id": payment_id,
        "order": orders[payment.order_id],
        "payment": payment
    }


@router.put("/{payment_id}")
def update_payment(payment_id: int, payment: Payment):
    if payment_id not in payments:
        raise HTTPException(
            status_code=404,
            detail="Payment not found"
        )

    if payment.amount <= 0:
        raise HTTPException(
            status_code=400,
            detail="Payment amount must be greater than 0"
        )

    payments[payment_id] = payment

    return {
        "message": "Payment updated",
        "payment": payment
    }


@router.delete("/{payment_id}")
def delete_payment(payment_id: int):
    if payment_id not in payments:
        raise HTTPException(
            status_code=404,
            detail="Payment not found"
        )

    deleted_payment = payments.pop(payment_id)

    return {
        "message": "Payment deleted",
        "payment": deleted_payment
    }