from flask import Flask
import logging
from config import Config
from flask_admin import Admin
from flask_admin import AdminIndexView, expose
from flask_admin.contrib.sqla import ModelView
from flask import redirect, request, url_for
from flask_login import current_user
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)
class MyAdminIndexView(AdminIndexView):
	def is_accessible(self):
		return current_user.is_authenticated and getattr(current_user, 'is_admin', False)

	def inaccessible_callback(self, name, **kwargs):
		return redirect(url_for('login', next=request.url))


class MyModelView(ModelView):
	def is_accessible(self):
		return current_user.is_authenticated and getattr(current_user, 'is_admin', False)

	def inaccessible_callback(self, name, **kwargs):
		return redirect(url_for('login', next=request.url))


admin = Admin(app, name="crabeater.ink", index_view=MyAdminIndexView())
migrate = Migrate(app, db)
login = LoginManager(app)
app.logger.setLevel(logging.DEBUG)

from app.models import User, BlogPost, GalleryPost, AskboxPost

# Add admin views (secured)
admin.add_view(MyModelView(User, db.session, name="Users"))
admin.add_view(MyModelView(BlogPost, db.session, name="Blog"))
admin.add_view(MyModelView(GalleryPost, db.session, name="Gallery"))
admin.add_view(MyModelView(AskboxPost, db.session, name="Askbox"))

from app import routes
login.login_view = 'login'
