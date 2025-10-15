# seed_user.py  (place next to run.py)
from app import app, db
from app.models import *  # make sure your User model is imported

# Change these if you like
USERNAME = "tester"
EMAIL = "tester@example.com"
PASSWORD = "Test1234!"

with app.app_context():
    # Try to find the User class; if yours is named differently, change 'User' below.
    try:
        user_cls = User
    except NameError:
        raise SystemExit("⚠️ Couldn't find class 'User'. Open app/models.py and change 'User' here to your actual user model class.")

    # Skip if it already exists
    existing = db.session.execute(db.select(user_cls).filter_by(username=USERNAME)).scalar_one_or_none()
    if existing:
        print("ℹ️ User already exists, skipping")
    else:
        u = user_cls(username=USERNAME, email=EMAIL)  # adjust field names if your model differs

        # Set password (supports common patterns)
        if hasattr(u, "set_password"):
            u.set_password(PASSWORD)
        elif hasattr(u, "password_hash"):
            # werkzeug-style
            from werkzeug.security import generate_password_hash
            u.password_hash = generate_password_hash(PASSWORD)
        elif hasattr(u, "password"):
            # plain column named 'password' (not recommended, but just in case)
            u.password = PASSWORD
        else:
            raise SystemExit("⚠️ Could not find a password field/method on your User model. Update seed_user.py to match your model.")

        db.session.add(u)
        db.session.commit()
        print(f"✅ Seeded user '{USERNAME}'")
