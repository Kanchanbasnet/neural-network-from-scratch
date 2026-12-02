import random  # noqa: I001
from datetime import date
from decimal import Decimal

from faker import Faker
from sqlalchemy.orm import Session

from sql_agent.database.connection import engine

from sql_agent.database.models.customer import Customer
from sql_agent.database.models.accounts import Account
from sql_agent.database.models.cards import Card
from sql_agent.database.models.transactions import Transaction
from sql_agent.database.models.loan import Loan
from sql_agent.database.models.loan_payment import LoanPayment

fake = Faker("de_DE")

random.seed(42)
Faker.seed(42)


def random_money(low, high):
    return Decimal(str(round(random.uniform(low, high), 2)))


def clear_tables():
    with Session(engine) as session:
        for model in [LoanPayment, Loan, Transaction, Card, Account, Customer]:
            session.query(model).delete()
        session.commit()
    print("Old data cleared.")


def seed_customers(count: int = 50):
    customers = []

    for i in range(count):
        customer = Customer(
            first_name=fake.first_name(),
            last_name=fake.last_name(),
            email=f"customer.{i + 1}@gmail.com",
            phone=fake.phone_number(),
            date_of_birth=fake.date_of_birth(minimum_age=18, maximum_age=70),
            city=fake.city(),
            status=random.choices(["active", "inactive"], weights=[90, 10])[0],
            created_at=fake.date_time_between(start_date="-5y", end_date="now"),
        )
        customers.append(customer)

    with Session(engine) as session:
        session.add_all(customers)
        session.commit()

    print(f"Added {count} customers.")


def seed_accounts(count: int = 100):
    with Session(engine) as session:
        customers = session.query(Customer).all()

        if not customers:
            print("No customers found. Seed customers first.")
            return

        accounts = []
        for _ in range(count):
            customer = random.choice(customers)
            account = Account(
                customer_id=customer.customer_id,
                account_number=str(random.randint(10**15, 10**16 - 1)),
                account_type=random.choice(["checking", "savings"]),
                balance=random_money(100, 50000),
                created_at=fake.date_time_between(
                    start_date=customer.created_at,
                    end_date="now",
                ),
                status=random.choices(
                    ["active", "closed", "frozen"], weights=[90, 7, 3]
                )[0],
            )
            accounts.append(account)

        session.add_all(accounts)
        session.commit()
        print(f"Added {count} accounts.")


def seed_cards(count: int = 120):
    with Session(engine) as session:
        # Only active accounts get cards
        accounts = session.query(Account).filter(Account.status == "active").all()

        if not accounts:
            print("No active accounts found. Seed accounts first.")
            return

        cards = []
        for _ in range(count):
            account = random.choice(accounts)
            card = Card(
                account_id=account.account_id,
                card_type=random.choice(["debit", "credit"]),
                status=random.choices(
                    ["active", "blocked", "expired"], weights=[70, 10, 20]
                )[0],
                issued_at=fake.date_time_between(
                    start_date=account.created_at,
                    end_date="now",
                ),
            )
            cards.append(card)

        session.add_all(cards)
        session.commit()
        print(f"Added {count} cards.")


def seed_transactions(count: int = 1000):
    with Session(engine) as session:
        accounts = session.query(Account).filter(Account.status == "active").all()

        if not accounts:
            print("No active accounts found. Seed accounts first.")
            return

        transactions = []
        for _ in range(count):
            account = random.choice(accounts)
            transaction = Transaction(
                account_id=account.account_id,
                transaction_type=random.choice(["deposit", "withdrawal", "transfer"]),
                amount=random_money(5, min(2000, float(account.balance))),
                transaction_date=fake.date_time_between(
                    start_date=account.created_at,
                    end_date="now",
                ),
                status=random.choices(
                    ["completed", "pending", "failed", "reversed"],
                    weights=[85, 7, 5, 3],
                )[0],
                description=fake.sentence(nb_words=5),
            )
            transactions.append(transaction)

        session.add_all(transactions)
        session.commit()
        print(f"Added {count} transactions.")


def seed_loans(count: int = 40):
    with Session(engine) as session:
        accounts = session.query(Account).filter(Account.status == "active").all()

        if not accounts:
            print("No active accounts found. Seed accounts first.")
            return

        loans = []
        for _ in range(count):
            account = random.choice(accounts)
            loan = Loan(
                customer_id=account.customer_id,
                loan_type=random.choice(["personal", "home", "auto"]),
                principal_amount=random_money(1000, 50000),
                interest_rate=random_money(1.5, 9.5),
                loan_date=fake.date_between(
                    start_date=account.created_at.date(),
                    end_date="today",
                ),
                status=random.choices(
                    ["active", "closed", "defaulted"],
                    weights=[70, 25, 5],
                )[0],
            )
            loans.append(loan)

        session.add_all(loans)
        session.commit()
        print(f"Added {count} loans.")


def seed_loan_payments(count: int = 200):
    with Session(engine) as session:
        loans = session.query(Loan).all()

        if not loans:
            print("No loans found. Seed loans first.")
            return

        loan_payments = []
        for _ in range(count):
            loan = random.choice(loans)
            loan_payment = LoanPayment(
                loan_id=loan.loan_id,
                amount=random_money(50, 500),
                payment_date=fake.date_between(
                    start_date=loan.loan_date,
                    end_date=date.today(),
                ),
                status=random.choices(
                    ["paid", "pending", "failed"],
                    weights=[85, 10, 5],
                )[0],
            )
            loan_payments.append(loan_payment)

        session.add_all(loan_payments)
        session.commit()
        print(f"Added {count} loan payments.")


if __name__ == "__main__":
    clear_tables()
    seed_customers()
    seed_accounts()
    seed_cards()
    seed_transactions()
    seed_loans()
    seed_loan_payments()
    print("Seeding finished.")