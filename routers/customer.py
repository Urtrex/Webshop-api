from fastapi import APIRouter, HTTPException
from pydantic import BaseModel


class Customer(BaseModel):
    name: str
    address: str


router = APIRouter(
    prefix="/customer",
    tags=["Customer"]
)


customers = {
    1: Customer(name="Jan Baksteen", address="Muurstraat 12"),
    2: Customer(name="Fatima Fietsbel", address="Belweg 8"),
    3: Customer(name="Merijn Konings", address="CodeLaan 404"),
    4: Customer(name="Yunus de Grote", address="Kasteelplein 1"),
    5: Customer(name="Henk USB", address="Poort 3.0"),
    6: Customer(
        name="Sjaak Toetsenbord",
        address="Ctrl+Alt+Delstraat 7"
    ),
    7: Customer(name="Kees Koffie", address="Caffeineweg 24"),
    8: Customer(name="Lisa Lasagne", address="Pastapad 13"),
    9: Customer(name="Bob de Bouwer", address="Hamerlaan 99"),
    10: Customer(name="Anja Antivirus", address="Firewallstraat 11"),
    11: Customer(name="Piet Pannenkoek", address="Stroopstraat 5"),
    12: Customer(name="Gerda Gamer", address="RGB Boulevard 64"),
    13: Customer(
        name="Meneer Debug",
        address="NullPointer Avenue 0"
    ),
}


@router.get("")
def get_customers():
    return customers


@router.get("/{customer_id}")
def get_customer(customer_id: int):
    customer = customers.get(customer_id)

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer


@router.post("/{customer_id}", status_code=201)
def create_customer(customer_id: int, customer: Customer):
    if customer_id in customers:
        raise HTTPException(
            status_code=409,
            detail="Customer ID already exists"
        )

    customers[customer_id] = customer

    return {
        "message": "Customer added",
        "customer_id": customer_id,
        "customer": customer
    }


@router.delete("/{customer_id}")
def delete_customer(customer_id: int):
    if customer_id not in customers:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    deleted_customer = customers.pop(customer_id)

    return {
        "message": "Customer deleted",
        "customer": deleted_customer
    }