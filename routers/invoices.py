from pydantic import BaseModel
from fastapi import APIRouter, HTTPException

router = APIRouter(
    prefix="/invoices",
    tags=["Invoices"]
)


class Invoice(BaseModel):
    order_id: int
    customer_id: int
    amount: float
    paid: bool


invoices = {
    1: Invoice(
        order_id=1,
        customer_id=1,
        amount=999.99,
        paid=True
    ),
    2: Invoice(
        order_id=2,
        customer_id=2,
        amount=249.95,
        paid=False
    ),
    3: Invoice(
        order_id=3,
        customer_id=3,
        amount=79.99,
        paid=False
    ),
}


@router.get("/")
def get_invoices():
    return invoices


@router.get("/{invoice_id}")
def get_invoice(invoice_id: int):
    invoice = invoices.get(invoice_id)

    if invoice is None:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )

    return invoice


@router.post("/{invoice_id}", status_code=201)
def create_invoice(invoice_id: int, invoice: Invoice):
    if invoice_id in invoices:
        raise HTTPException(
            status_code=409,
            detail="Invoice ID already exists"
        )

    if invoice.amount <= 0:
        raise HTTPException(
            status_code=400,
            detail="Invoice amount must be greater than 0"
        )

    invoices[invoice_id] = invoice

    return {
        "message": "Invoice added",
        "invoice": invoice
    }


@router.put("/{invoice_id}")
def update_invoice(invoice_id: int, invoice: Invoice):
    if invoice_id not in invoices:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )

    if invoice.amount <= 0:
        raise HTTPException(
            status_code=400,
            detail="Invoice amount must be greater than 0"
        )

    invoices[invoice_id] = invoice

    return {
        "message": "Invoice updated",
        "invoice": invoice
    }


@router.delete("/{invoice_id}")
def delete_invoice(invoice_id: int):
    if invoice_id not in invoices:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )

    deleted_invoice = invoices.pop(invoice_id)

    return {
        "message": "Invoice deleted",
        "invoice": deleted_invoice
    }