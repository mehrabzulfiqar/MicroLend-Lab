import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app import app, db
from models import User, Borrower, Loan

borrowers_data = [
    ("Ali Ahmed", "TEST-ID-1001", "TEST-BANK-1001"),
    ("Sara Khan", "TEST-ID-1002", "TEST-BANK-1002"),
    ("Usman Malik", "TEST-ID-1003", "TEST-BANK-1003"),
    ("Ayesha Noor", "TEST-ID-1004", "TEST-BANK-1004"),
    ("Hamza Iqbal", "TEST-ID-1005", "TEST-BANK-1005")
]

loans_data = [
    (10000, "Active"),
    (15000, "Paid"),
    (20000, "Active"),
    (12000, "Pending"),
    (18000, "Active")
]

with app.app_context():

    db.create_all()

    if Borrower.query.count() == 0:

        for data, loan in zip(borrowers_data, loans_data):

            borrower = Borrower(
                full_name=data[0],
                identity_number=data[1],
                bank_reference=data[2]
            )

            db.session.add(borrower)
            db.session.flush()

            new_loan = Loan(
                borrower_id=borrower.id,
                loan_amount=loan[0],
                repayment_status=loan[1]
            )

            db.session.add(new_loan)

        db.session.commit()

    print("Sample borrower data created successfully!")

    print("Total borrowers:", Borrower.query.count())
    print("Total loans:", Loan.query.count())
