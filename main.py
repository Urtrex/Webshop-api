from fastapi import FastAPI

from routers import (
    orders,
    customer,
    product,
    shopping_cart,
    payments,
    invoices,
)


app = FastAPI(
    title="Webshop API",
    version="1.0.0"
)


app.include_router(orders.router)
app.include_router(customer.router)
app.include_router(product.router)
app.include_router(shopping_cart.router)
app.include_router(payments.router)
app.include_router(invoices.router)


@app.get("/")
def root():
    return {
        "message": "Welkom bij de Webshop API",
        "documentation": "/docs"
    }
