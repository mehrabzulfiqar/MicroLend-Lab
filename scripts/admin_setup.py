import sys
import os

sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from app import app
from extensions import db
from models import User

with app.app_context():
    db.create_all()

    admin = User.query.filter_by(username="testadmin").first()

    if not admin:
        admin = User(username="testadmin")
        admin.set_password(os.environ["LAB_ADMIN_PASSWORD"])
        db.session.add(admin)
        db.session.commit()
        print("Test account created successfully!")
    else:
        print("Test account already exists!")
