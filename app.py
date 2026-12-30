from flask import Flask, render_template, request, redirect, url_for, session
from extensions import db
from werkzeug.security import check_password_hash
import os

app = Flask(__name__)

app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'local-development-key')

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///microlend.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def home():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))

    return render_template('index.html')


@app.route('/login', methods=['POST'])
def login():
    from models import User

    username = request.form.get('username', '').strip()
    password = request.form.get('password', '')

    user = User.query.filter_by(username=username).first()

    if user and user.check_password(password):
        session['user_id'] = user.id
        return redirect(url_for('dashboard'))

    return render_template('index.html', error='Invalid username or password')


@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('home'))

    from models import Borrower, Loan

    borrowers = Borrower.query.all()
    loans = Loan.query.all()

    return render_template(
        'dashboard.html',
        borrowers=borrowers,
        loans=loans
    )


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))


@app.route('/health')
def health():
    return {'status': 'MicroLend is running'}


if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(host='127.0.0.1', port=5000, debug=False)
