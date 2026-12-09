
from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    DateTime,
    ForeignKey,
    CheckConstraint,
    UniqueConstraint,
    ForeignKeyConstraint,
    func
)
from sqlalchemy.orm import relationship

from app.database import Base


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    created_at = Column(DateTime, server_default=func.now())

    recipients = relationship("Recipient", back_populates="customer")
    transfers = relationship(
        "Transfer",
        back_populates="customer",
        overlaps="recipient,transfers"
    )


class Recipient(Base):
    __tablename__ = "recipients"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    full_name = Column(String(100), nullable=False)
    phone_number = Column(String(30), nullable=False)

    __table_args__ = (
        UniqueConstraint("id", "customer_id"),
    )

    customer = relationship("Customer", back_populates="recipients")
    transfers = relationship(
        "Transfer",
        back_populates="recipient",
        overlaps="customer,transfers"
    )


class Transfer(Base):
    __tablename__ = "transfers"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    recipient_id = Column(Integer, nullable=False)
    amount = Column(Numeric(12, 2), nullable=False)
    fee = Column(Numeric(12, 2), nullable=False)
    total = Column(Numeric(12, 2), nullable=False)
    status = Column(String(20), nullable=False, default="PENDING")
    created_at = Column(DateTime, server_default=func.now())

    __table_args__ = (
        ForeignKeyConstraint(
            ["recipient_id", "customer_id"],
            ["recipients.id", "recipients.customer_id"]
        ),
        CheckConstraint("amount BETWEEN 10 AND 1000"),
        CheckConstraint("fee >= 2"),
        CheckConstraint("total = amount + fee"),
        CheckConstraint(
            "status IN ('PENDING', 'PAID', 'FAILED', 'CANCELLED')"
        ),
    )

    customer = relationship(
        "Customer",
        back_populates="transfers",
        overlaps="recipient,transfers"
    )

    recipient = relationship(
        "Recipient",
        back_populates="transfers",
        overlaps="customer,transfers"
    )
