from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class Customer(BaseModel):
    name: str
    address: str


customers = {
    1: Customer(name="Yunus", address="Ergens"),
    2: Customer(name="Merijn", address="Ergens anders"),
    3: Customer(name="Keyboard", address= "Desk"),
}

@app.get("customers")
def get_customers():
    return customers