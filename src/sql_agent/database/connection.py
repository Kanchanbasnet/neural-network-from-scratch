import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

from sql_agent.database.base import Base

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
READONLY_DATABASE_URL = os.getenv("READONLY_DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("Database URL is not configured.")

if not READONLY_DATABASE_URL:
    raise ValueError("Read-only database URL is not configured.")

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
readonly_engine = create_engine(READONLY_DATABASE_URL, pool_pre_ping=True)


def test_connection():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
            print("Database connection successful.")
    except Exception as e:
        print(f"Database connection failed: {e}")


def create_tables():
    from sql_agent.database import (  # noqa: I001
        Customer,
        Card,
        Account,
        Loan,
        LoanPayment, 
        Transaction,
    )

    Base.metadata.create_all(bind=engine)
    print("Database Tables created successfully.")


# if __name__ == "__main__":
#     test_connection()
