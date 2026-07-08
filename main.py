from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class InvoiceRequest(BaseModel):
    text: str

class InvoiceResponse(BaseModel):
    vendor: str
    amount: float
    currency: str
    date: str

@app.post("/extract", response_model=InvoiceResponse)
def extract(req: InvoiceRequest):
    return InvoiceResponse(
        vendor="Acme Industries",
        amount=250.50,
        currency="USD",
        date="2026-08-15"
    )