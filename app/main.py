
from decimal import Decimal
from typing import Optional

from fastapi import FastAPI, Depends, HTTPException, Query
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy.orm import Session
from sqlalchemy import desc
from sqlalchemy import text

from app.database import get_db, engine
from app.models import Customer, Recipient, Transfer
from app.fees import calculate_fee


app = FastAPI(
    title="Wiremit Transfer API",
    description="API for managing USD transfers",
    version="1.0.0"
)


# Request schema
class TransferCreate(BaseModel):
    customer_id: int
    recipient_id: int
    amount: Decimal = Field(gt=0)


# Response schema
class TransferResponse(BaseModel):
    id: int
    customer_id: int
    recipient_id: int
    amount: Decimal
    fee: Decimal
    total: Decimal
    status: str

    model_config = ConfigDict(from_attributes=True)


# HEALTH CHECK
@app.get("/health")
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {"status": "ok"}

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database is unavailable"
        )


# CREATE TRANSFER
@app.post("/transfers", response_model=TransferResponse, status_code=201)
def create_transfer(
    transfer_data: TransferCreate,
    db: Session = Depends(get_db)
):
    if transfer_data.amount < Decimal("10") or transfer_data.amount > Decimal("1000"):
        raise HTTPException(
            status_code=400,
            detail="Transfer amount must be between $10 and $1,000"
        )

    customer = db.query(Customer).filter(
        Customer.id == transfer_data.customer_id
    ).first()

    if not customer:
        raise HTTPException(status_code=400, detail="Customer does not exist")

    recipient = db.query(Recipient).filter(
        Recipient.id == transfer_data.recipient_id,
        Recipient.customer_id == transfer_data.customer_id
    ).first()

    if not recipient:
        raise HTTPException(
            status_code=400,
            detail="Recipient does not belong to this customer"
        )

    fee = calculate_fee(transfer_data.amount)
    total = transfer_data.amount + fee

    new_transfer = Transfer(
        customer_id=transfer_data.customer_id,
        recipient_id=transfer_data.recipient_id,
        amount=transfer_data.amount,
        fee=fee,
        total=total,
        status="PENDING"
    )

    db.add(new_transfer)
    db.commit()
    db.refresh(new_transfer)

    return new_transfer


# GET TRANSFER BY ID
@app.get("/transfers/{transfer_id}", response_model=TransferResponse)
def get_transfer(
    transfer_id: int,
    db: Session = Depends(get_db)
):
    transfer = db.query(Transfer).filter(
        Transfer.id == transfer_id
    ).first()

    if not transfer:
        raise HTTPException(status_code=404, detail="Transfer not found")

    return transfer


# CANCEL TRANSFER
@app.patch("/transfers/{transfer_id}/cancel")
def cancel_transfer(
    transfer_id: int,
    db: Session = Depends(get_db)
):
    transfer = db.query(Transfer).filter(
        Transfer.id == transfer_id
    ).first()

    if not transfer:
        raise HTTPException(status_code=404, detail="Transfer not found")

    if transfer.status != "PENDING":
        raise HTTPException(
            status_code=409,
            detail="Only pending transfers can be cancelled"
        )

    transfer.status = "CANCELLED"
    db.commit()
    db.refresh(transfer)

    return {
        "message": "Transfer cancelled successfully",
        "transfer": transfer
    }


# CUSTOMER TRANSFER HISTORY
@app.get("/customers/{customer_id}/transfers")
def customer_transfers(
    customer_id: int,
    status: Optional[str] = Query(default=None),
    db: Session = Depends(get_db)
):
    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    query = db.query(Transfer).filter(
        Transfer.customer_id == customer_id
    )

    if status:
        allowed_statuses = ["PENDING", "PAID", "FAILED", "CANCELLED"]

        if status.upper() not in allowed_statuses:
            raise HTTPException(status_code=400, detail="Invalid status")

        query = query.filter(Transfer.status == status.upper())

    return query.order_by(desc(Transfer.created_at)).all()
