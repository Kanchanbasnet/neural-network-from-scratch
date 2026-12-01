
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


class Loan(Base):
    __tablename__ = "loans"

    loan_id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )
    customer_id: Mapped[int] = mapped_column(
        ForeignKey("customers.customer_id"), nullable=False
    )
    loan_type: Mapped[str] = mapped_column(
        String(20), nullable=False
    )
    principal_amount: Mapped[float] = mapped_column(
        Numeric(12, 2), nullable=False
    )
    interest_rate: Mapped[float] = mapped_column(
        Numeric(5, 2), nullable=False
    )
    loan_date: Mapped[date] = mapped_column(
        Date, nullable=False
    )
    status: Mapped[str] = mapped_column(
        String(20), nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "loan_type IN ('personal', 'home', 'auto')",
            name="check_loan_type",
        ),
        CheckConstraint(
            "principal_amount > 0",
            name="check_loan_amount",
        ),
        CheckConstraint(
            "interest_rate >= 0 AND interest_rate <= 100",
            name="check_loan_interest_rate",
        ),
        CheckConstraint(
            "status IN ('active', 'closed', 'defaulted')",
            name="check_loan_status",
        ),
    )
