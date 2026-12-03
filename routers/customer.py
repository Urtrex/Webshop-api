from pydantic import BaseModel
from fastapi import APIRouter, HTTPException

router = APIRouter(
    prefix="/customer",
    tags=["customer"]
)


class customer(BaseModel):
    name: str
    address: str


customers = {
    1: customer(name="Jan Baksteen", address="Muurstraat 12"),
    2: customer(name="Fatima Fietsbel", address="Belweg 8"),
    3: customer(name="Merijn Konings", address="CodeLaan 404"),
    4: customer(name="Yunus de Grote", address="Kasteelplein 1"),
    5: customer(name="Henk USB", address="Poort 3.0"),
    6: customer(
        name="Sjaak Toetsenbord",
        address="Ctrl+Alt+Delstraat 7"
    ),
    7: customer(name="Kees Koffie", address="Caffeineweg 24"),
    8: customer(name="Lisa Lasagne", address="Pastapad 13"),
    9: customer(name="Bob de Bouwer", address="Hamerlaan 99"),
    10: customer(name="Anja Antivirus", address="Firewallstraat 11"),
    11: customer(name="Piet Pannenkoek", address="Stroopstraat 5"),
    12: customer(name="Gerda Gamer", address="RGB Boulevard 64"),
    13: customer(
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
        "customer": customer
    }