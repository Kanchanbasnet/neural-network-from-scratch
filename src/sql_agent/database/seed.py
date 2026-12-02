import random  # noqa: I001
import uuid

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

def seed_customers(count:int = 20):
    statuses = ["active"] * 18 + ["inactive"] * 2
    random.shuffle(statuses)
    
    customers = []
    
    for status in statuses[:count]:
        unique_id = uuid.uuid4().hex[:8]
        customer = Customer(
            first_name=fake.first_name(),
            last_name=fake.last_name(),
            email= f"customer.{unique_id}@gmail.com",
            phone=fake.phone_number(),
            date_of_birth=fake.date_of_birth(minimum_age=18, maximum_age=70),
            city=fake.city(),
            status=status
            
            
        )
        customers.append(customer)
    
    with Session(engine) as session:
        session.add_all(customers)
        session.commit()
        
    print(f"Successfully added {count}customers data.")
    
    
def seed_accounts(count: int = 30):

    with Session(engine) as session:
        customers = session.query(Customer).all()
        
        if not customers:
            print("No customers found. Seed Customers first")
            return
        
        accounts = []
        for i in range(count):
            account = Account(
                customer_id=random.choice(customers).customer_id,
                account_number=str(uuid.uuid4().int)[:16],
                account_type=random.choice(["checking", "savings"]),
                balance= fake.pydecimal(left_digits=5, right_digits=2, positive=True),
                created_at=fake.date_time_between(
                    start_date="-5y",
                    end_date="now",
                ),
                status=random.choices(["active", "closed", "frozen"], weights=[90, 7, 3])[0]
                
                
            )
            accounts.append(account)
        
        session.add_all(accounts)
        session.commit()
        print(f"Successfully added {count} accounts successfully.")
        
 
def seed_cards(count:int = 40):
    with Session(engine) as session:
        accounts = session.query(Account).all()
        
        if not accounts:
            print("NO account! First Account should be created!!")
            return
        cards = []
        
        for _ in range(count):
            card = Card(
                account_id= random.choice(accounts).account_id,
                card_type=random.choice(["debit", "credit"]),
                status=random.choices(["active", "blocked", "expired"], weights=[70, 10, 20])[0],
                issued_at=fake.date_time_between(
                    start_date="-5y",
                    end_date="now"
                )
            )
            cards.append(card)
        session.add_all(cards)
        session.commit()
        print(f"Successfully added {count} cards successfully.")
        
def seed_transactions(count: int = 300):
    with Session(engine) as session:
        accounts = session.query(Account).all()

        if not accounts:
            print("No accounts found. Seed accounts first.")
            return

        transactions = []

        for _ in range(count):
            transaction = Transaction(
                account_id=random.choice(accounts).account_id,
                transaction_type=random.choice(
                    ["deposit", "withdrawal", "transfer"]
                ),
                amount=fake.pydecimal(
                    left_digits=4,
                    right_digits=2,
                    positive=True,
                ),
                transaction_date=fake.date_time_between(
                    start_date="-3y",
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

        print(f"Successfully inserted {count} transactions!")   

def seed_loans(count: int = 20):
    with Session(engine) as session:
        customers = session.query(Customer).all()

        if not customers:
            print("No customers found. Seed customers first.")
            return

        loans = []

        for _ in range(count):
            loan = Loan(
                customer_id=random.choice(customers).customer_id,
                loan_type=random.choice(
                    ["personal", "home", "auto"]
                ),
                principal_amount=fake.pydecimal(
                    left_digits=5,
                    right_digits=2,
                    positive=True,
                ),
                interest_rate=fake.pydecimal(
                    left_digits=1,
                    right_digits=2,
                    positive=True,
                ),
                loan_date=fake.date_between(
                    start_date="-5y",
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

        print(f"Successfully inserted {count} loans!")  
        
def seed_loan_payments(count: int = 100):
    with Session(engine) as session:
        loans = session.query(Loan).all()

        if not loans:
            print("No loans found. Seed loans first.")
            return

        loan_payments = []

        for _ in range(count):
            loan_payment = LoanPayment(
                loan_id=random.choice(loans).loan_id,
                amount=fake.pydecimal(
                    left_digits=3,
                    right_digits=2,
                    positive=True,
                ),
                payment_date=fake.date_between(
                    start_date="-3y",
                    end_date="today",
                ),
                status=random.choices(
                    ["paid", "pending", "failed"],
                    weights=[85, 10, 5],
                )[0],
            )

            loan_payments.append(loan_payment)

        session.add_all(loan_payments)
        session.commit()

        print(f"Successfully inserted {count} loan payments!") 
    
    
    

        
    
    
    
    