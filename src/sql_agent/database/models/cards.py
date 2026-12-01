
from datetime import date

from sqlalchemy import (
    CheckConstraint,
    Date,
    ForeignKey,
    Integer,
    String,
)
from sqlalchemy.orm import Mapped, mapped_column

from sql_agent.database.base import Base


class Card(Base):
    __tablename__ = "cards"

    card_id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )
    account_id: Mapped[int] = mapped_column(
        ForeignKey("accounts.account_id"), nullable=False
    )
    card_type: Mapped[str] = mapped_column(
        String(20), nullable=False
    )
    status: Mapped[str] = mapped_column(
        String(20), nullable=False
    )
    issued_at: Mapped[date] = mapped_column(
        Date, nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "card_type IN ('debit', 'credit')",
            name="check_card_type",
        ),
        CheckConstraint(
            "status IN ('active', 'blocked', 'expired')",
            name="check_card_status",
        ),
    )
