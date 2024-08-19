import os
import logging
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_restful import Api
from flask_wtf.csrf import CSRFProtect


app = Flask(__name__)
api = Api(app)
app.config['SECRET_KEY'] = b'WR#&f&+%78er0we=%799eww+#7^90-;s'
login = LoginManager(app)
login.login_view = 'home_page'

logging.basicConfig(level=logging.DEBUG)


basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'data', 'data.sqlite')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
app.config['UPLOAD_FOLDER'] = os.path.join(basedir, 'data', 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 1 * 1024 * 1024

csrf = CSRFProtect(app)

from backend import views
from backend.models import User

@app.shell_context_processor
def make_shell_context():
    return dict(db=db, User=User, LoginManager=LoginManager)
