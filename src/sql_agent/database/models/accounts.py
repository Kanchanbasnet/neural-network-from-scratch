from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
)
from sqlalchemy.orm import Mapped, mapped_column

from sql_agent.database.base import Base


class Account(Base):
    __tablename__ = "accounts"

    account_id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )
    customer_id: Mapped[int] = mapped_column(
        ForeignKey("customers.customer_id"), nullable=False
    )
    account_number: Mapped[str] = mapped_column(
        String(20), unique=True, nullable=False
    )
    account_type: Mapped[str] = mapped_column(
        String(20), nullable=False
    )
    balance: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False
    )
    status: Mapped[str] = mapped_column(
        String(20), nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "account_type IN ('checking', 'savings')",
            name="check_account_type",
        ),
        CheckConstraint(
            "status IN ('active', 'closed', 'frozen')",
            name="check_account_status",
        ),
        CheckConstraint(
            "balance >= 0",
            name="check_account_balance",
        ),
    )