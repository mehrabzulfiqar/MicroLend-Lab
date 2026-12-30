from extensions import db
from werkzeug.security import generate_password_hash, check_password_hash


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='user')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Borrower(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    identity_number = db.Column(db.String(30), unique=True)
    bank_reference = db.Column(db.String(30))
    loans = db.relationship('Loan', backref='borrower', lazy=True)


class Loan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    borrower_id = db.Column(
        db.Integer,
        db.ForeignKey('borrower.id'),
        nullable=False
    )
    loan_amount = db.Column(db.Float, nullable=False)
    repayment_status = db.Column(db.String(30), nullable=False)
