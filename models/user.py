from models.database import db
from flask_login import UserMixin
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from datetime import datetime

bcrypt = Bcrypt()
login_manager = LoginManager()

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(60), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship to user preferences
    # preferences = db.relationship('UserPreference', backref='user', uselist=False)

    def __repr__(self):
        return f"User('{self.username}', '{self.email}')"
