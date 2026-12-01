from datetime import date

from sqlalchemy import (
    CheckConstraint,
    Date,
    ForeignKey,
    Integer,
    Numeric,
    String,
)
from sqlalchemy.orm import Mapped, mapped_column

from sql_agent.database.base import Base


class LoanPayment(Base):
    __tablename__ = "loan_payments"

    payment_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    loan_id: Mapped[int] = mapped_column(ForeignKey("loans.loan_id"), nullable=False)
    amount: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    payment_date: Mapped[date] = mapped_column(Date, nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False)

    __table_args__ = (
        CheckConstraint(
            "amount > 0",
            name="check_payment_amount",
        ),
        CheckConstraint(
            "status IN ('paid', 'pending', 'failed')",
            name="check_payment_status",
        ),
    )
