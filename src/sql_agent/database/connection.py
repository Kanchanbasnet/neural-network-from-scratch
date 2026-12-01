import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

from sql_agent.database.base import Base

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)


def test_connection():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
            print("Database connection successful.")
    except Exception as e:
        print(f"Database connection failed: {e}")


def create_tables():
    from sql_agent.database import (
        Account,
        Card,
        Customer,
        Loan,
        LoanPayment,
        Transaction,
    )

    Base.metadata.create_all(bind=engine)
    print("Database Tables created successfully.")


# if __name__ == "__main__":
#     test_connection()
