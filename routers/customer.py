from pydantic import BaseModel
from fastapi import APIRouter

router = APIRouter(
    prefix="/customer",
    tags=["Customer"]
)

class Customer(BaseModel):
    name: str
    address: str


Customers = {
    1: Customer(name="Jan Baksteen", address="Muurstraat 12"),
    2: Customer(name="Fatima Fietsbel", address="Belweg 8"),
    3: Customer(name="Merijn Konings", address="CodeLaan 404"),
    4: Customer(name="Yunus de Grote", address="Kasteelplein 1"),
    5: Customer(name="Henk USB", address="Poort 3.0"),
    6: Customer(name="Sjaak Toetsenbord", address="Ctrl+Alt+Delstraat 7"),
    7: Customer(name="Kees Koffie", address="Caffeineweg 24"),
    8: Customer(name="Lisa Lasagne", address="Pastapad 13"),
    9: Customer(name="Bob de Bouwer", address="Hamerlaan 99"),
    10: Customer(name="Anja Antivirus", address="Firewallstraat 11"),
    11: Customer(name="Piet Pannenkoek", address="Stroopstraat 5"),
    12: Customer(name="Gerda Gamer", address="RGB Boulevard 64"),
    13: Customer(name="Meneer Debug", address="NullPointer Avenue 0"),
}

@router.get("/customers/{customer_id}")
def get_customer(customer_id: int):
    return customers.get(customer_id)

@router.post("/customers/{customer_id}")
def create_customer(customer_id: int, customer: Customer):
    customers[customer_id] = customer
    return {"message": "Customer added", "customer": customer}

@router.get("/customers")
def get_customers():
    return customers
