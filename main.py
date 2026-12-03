from fastapi import FastAPI
from pydantic import BaseModel
from routers import orders, customer, product

app = FastAPI(
    title="Webshop API",
    version="1.0.0"
)

app.include_router(orders.router)
app.include_router(customer.router)
app.include_router(product.router)

@app.get("/")
def root():
    return {"message": "Welkom bij de Webshop API"}


