import sys
import os
import getpass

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
        password = getpass.getpass("Create test admin password: ")
        confirm = getpass.getpass("Confirm admin password: ")

        if not password or password != confirm:
            raise SystemExit("Passwords do not match or are empty.")

        admin = User(username="testadmin", role="admin")
        admin.set_password(password)
        db.session.add(admin)
    else:
        admin.role = "admin"

    db.session.commit()
    print("Admin account setup completed.")
