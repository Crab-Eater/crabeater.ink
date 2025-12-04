from typing import Optional
from datetime import datetime, timezone
import sqlalchemy as sa
import sqlalchemy.orm as so
from werkzeug.security import generate_password_hash, check_password_hash
from app import db

from flask_login import UserMixin

class User(UserMixin, db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    username: so.Mapped[str] = so.mapped_column(sa.String(64), index=True,
                                                unique=True)
    password_hash: so.Mapped[Optional[str]] = so.mapped_column(sa.String(256))
    is_admin: so.Mapped[bool] = so.mapped_column(sa.Boolean(), default=False)
    posts: so.WriteOnlyMapped['BlogPost'] = so.relationship(back_populates='author', passive_deletes=True)

    def __repr__(self):
        return self.username
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
class BlogPost(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    title: so.Mapped[str] = so.mapped_column(sa.String(256))
    body: so.Mapped[str] = so.mapped_column(sa.String(5000))
    timestamp: so.Mapped[datetime] = so.mapped_column(sa.DateTime(), index=True, default=lambda: datetime.now(timezone.utc))
    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), index=True)
    author: so.Mapped['User'] = so.relationship('User', back_populates='posts')

    def __repr__(self):
        return self.title
    
class GalleryPost(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    title: so.Mapped[str] = so.mapped_column(sa.String(256))
    image_filename: so.Mapped[str] = so.mapped_column(sa.String(256))
    description: so.Mapped[str] = so.mapped_column(sa.String(500))
    timestamp: so.Mapped[datetime] = so.mapped_column(sa.DateTime(), index=True, default=lambda: datetime.now(timezone.utc))
    
    def __repr__(self):
        return self.title

class AskboxPost(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    message: so.Mapped[str] = so.mapped_column(sa.String(512))
    author: so.Mapped[Optional[str]] = so.mapped_column(sa.String(32), default="Anonymous")
    timestamp: so.Mapped[datetime] = so.mapped_column(sa.DateTime(), index=True, default=lambda: datetime.now(timezone.utc))
    
    def __repr__(self):
        return format

from app import login
@login.user_loader
def load_user(id):
    return db.session.get(User, int(id))