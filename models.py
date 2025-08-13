from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def connect_db(app):
    """Connect Flask app to database."""
    db.app = app
    db.init_app(app)

class Pet(db.Model):
    """Pet available for adoption."""

    __tablename__ = "pets"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.Text, nullable=False)
    species = db.Column(db.Text, nullable=False)
    age = db.Column(db.Integer)
    photo_url = db.Column(db.Text)
    notes = db.Column(db.Text)
    available = db.Column(db.Boolean, default=True)