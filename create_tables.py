# create_tables.py  (place next to run.py, requirements.txt)
from app import app, db          # because your app/ has __init__.py
from app.models import *         # import ALL models so SQLAlchemy sees them

with app.app_context():
    db.create_all()
    print("✅ Tables created")
