
from datetime import datetime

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


class Transaction(Base):
    __tablename__ = "transactions"

    transaction_id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )
    account_id: Mapped[int] = mapped_column(
        ForeignKey("accounts.account_id"), nullable=False
    )
    transaction_type: Mapped[str] = mapped_column(
        String(20), nullable=False
    )
    amount: Mapped[float] = mapped_column(
        Numeric(12, 2), nullable=False
    )
    transaction_date: Mapped[datetime] = mapped_column(
        DateTime, nullable=False
    )
    status: Mapped[str] = mapped_column(
        String(20), nullable=False
    )
    description: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )

    __table_args__ = (
        CheckConstraint(
            "transaction_type IN ('deposit', 'withdrawal', 'transfer')",
            name="check_transaction_type",
        ),
        CheckConstraint(
            "amount > 0",
            name="check_transaction_amount",
        ),
        CheckConstraint(
            "status IN ('completed', 'pending', 'failed', 'reversed')",
            name="check_transaction_status",
        ),
    )
