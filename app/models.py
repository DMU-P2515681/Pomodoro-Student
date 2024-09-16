from app import db, login
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    money = db.Column(db.Boolean, nullable=False, default=False)
    treats = db.Column(db.Boolean, nullable=False, default=False)
    shopping = db.Column(db.Boolean, nullable=False, default=False)
    ltgoals = db.Column(db.Boolean, nullable=False, default=False)
    futureplans = db.Column(db.Boolean, nullable=False, default=False)
    rewards = db.Column(db.Boolean, nullable=False, default=False)
    grades = db.Column(db.Boolean, nullable=False, default=False)
    notfailing = db.Column(db.Boolean, nullable=False, default=False)
    deadlines = db.Column(db.Boolean, nullable=False, default=False)
    competition = db.Column(db.Boolean, nullable=False, default=False)
    recognition = db.Column(db.Boolean, nullable=False, default=False)
    mixture= db.Column(db.Boolean, nullable=False, default=False)
    loveofsubject = db.Column(db.Boolean, nullable=False, default=False)
    enjoyment = db.Column(db.Boolean, nullable=False, default=False)
    selfmotivation = db.Column(db.Boolean, nullable=False, default=False)
    selflearning = db.Column(db.Boolean, nullable=False, default=False)
    satisfaction = db.Column(db.Boolean, nullable=False, default=False)
    selfcompassion = db.Column(db.Boolean, nullable=False, default=False)
    mixture2 = db.Column(db.Boolean, nullable=False, default=False)
    subject = db.Column(db.String(150), nullable=True)  # Add subject field
    mood = db.Column(db.String(150), nullable=True)  # Add subject field
    logs = db.relationship('Log', backref='user', lazy=True)
    notes = db.relationship('Notes', backref='user', lazy=True)

    

    def set_password(self, password):
        self.password_hash = generate_password_hash(password, salt_length=32)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"User('{self.username}', '{self.email}')"
    

class Log(db.Model, UserMixin):
    __tablename__ = 'logs'
    log_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    task = db.Column(db.String(500), nullable=True)
    date = db.Column(db.Date, nullable=True)
    time_start = db.Column(db.Time, nullable=True)  # Changed to Time
    time_end = db.Column(db.Time, nullable=True)  # Changed to Time
    progress = db.Column(db.String(500), nullable=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    def __repr__(self):
        return f"log('{self.task}', '{self.date}' , '{self.time_start}', '{self.time_end}', '{self.progress}', '{self.User}')"


class Notes(db.Model, UserMixin):
    __tablename__ = 'notes'
    notes_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    note = db.Column(db.String(1000), nullable=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    def __repr__(self):
        return f"Notes('{self.note}')"

    
class Todo(db.Model):
    __tablename__ = 'todos'
    todo_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    todo = db.Column(db.String(500), nullable=False)
    completed = db.Column(db.Boolean, default=False)  # New field
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    def __repr__(self):
        return f"todo('{self.todo}')"

@login.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))