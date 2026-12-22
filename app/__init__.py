import os
import logging
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_restful import Api
from flask_wtf.csrf import CSRFProtect


app = Flask(__name__)
api = Api(app)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
login = LoginManager(app)
login.login_view = 'home_page'

logging.basicConfig(level=logging.DEBUG)


basedir = os.path.abspath(os.path.dirname(__file__))



uri = os.environ.get('DATABASE_URL')


if uri.startswith("postgres://"):
    uri = uri.replace("postgres://", "postgresql://", 1)
    
app.config['SQLALCHEMY_DATABASE_URI'] = uri

db = SQLAlchemy(app)
csrf = CSRFProtect(app)

from app import views


