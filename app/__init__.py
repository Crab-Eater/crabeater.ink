from flask import Flask
import logging
from config import Config
from flask_admin import Admin
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager

app = Flask(__name__)
admin = Admin(app, name="crabeater.ink")
app.config.from_object(Config)
db = SQLAlchemy(app)
migrate = Migrate(app, db)
login = LoginManager(app)
app.logger.setLevel(logging.DEBUG)

from app import routes
login.login_view = 'login'
