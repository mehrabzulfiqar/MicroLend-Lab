from flask import Flask, render_template, request, redirect, url_for, session
from extensions import db
from werkzeug.security import check_password_hash
import os
import logging
app = Flask(__name__)
os.makedirs('logs', exist_ok=True)

logging.basicConfig(
    filename='logs/microlend.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')

if not app.config['SECRET_KEY']:
    raise RuntimeError("SECRET_KEY environment variable is required")
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///microlend.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['SESSION_COOKIE_SECURE'] = False
db.init_app(app)

@app.route('/')
def home():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))

    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return redirect(url_for('home'))

    from models import User

    username = request.form.get('username', '').strip()
    password = request.form.get('password', '')

    if not username or not password:
        return render_template(
            'index.html',
            error='Username and password are required'
        )

    if len(username) > 50 or len(password) > 128:
        return render_template(
            'index.html',
            error='Input exceeds allowed length'
        )

    user = User.query.filter_by(username=username).first()

    if user and user.check_password(password):
        session.clear()
        session['user_id'] = user.id
        logger.info("Successful login: user_id=%s", user.id)
        return redirect(url_for('dashboard'))

    logger.warning(
        "Failed login attempt: username=%r source_ip=%s",
        username,
        request.remote_addr
    )
    return render_template(
        'index.html',
        error='Invalid username or password'
    )

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('home'))

    from models import User, Borrower, Loan

    current_user = db.session.get(User, session['user_id'])

    if not current_user or current_user.role != 'admin':
        logger.warning("Unauthorized dashboard access attempt")
        return 'Forbidden: Admin access required', 403

    borrowers = Borrower.query.all()
    loans = Loan.query.all()

    return render_template(
        'dashboard.html',
        borrowers=borrowers,
        loans=loans
    )



@app.route('/api/borrowers')
def api_borrowers():
    from models import User, Borrower

    if 'user_id' not in session:
        return {'error': 'Authentication required'}, 401

    current_user = db.session.get(User, session['user_id'])
    if not current_user or current_user.role != 'admin':
        return {'error': 'Admin access required'}, 403

    borrowers = Borrower.query.all()
    return {
        'borrowers': [
            {
                'id': b.id,
                'full_name': b.full_name,
                'identity_number': b.identity_number,
                'loan_count': len(b.loans)
            }
            for b in borrowers
        ]
    }


@app.route('/api/loans')
def api_loans():
    from models import User, Loan

    if 'user_id' not in session:
        return {'error': 'Authentication required'}, 401

    current_user = db.session.get(User, session['user_id'])
    if not current_user or current_user.role != 'admin':
        return {'error': 'Admin access required'}, 403

    loans = Loan.query.all()
    return {
        'loans': [
            {
                'id': loan.id,
                'borrower_id': loan.borrower_id,
                'loan_amount': loan.loan_amount,
                'repayment_status': loan.repayment_status
            }
            for loan in loans
        ]
    }

@app.route('/logout')
def logout():
    logger.info("User logged out: user_id=%s", session.get('user_id'))
    session.clear()
    return redirect(url_for('home'))


@app.route('/health')
def health():
    return {'status': 'MicroLend is running'}


if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(host='127.0.0.1', port=5000, debug=False)
