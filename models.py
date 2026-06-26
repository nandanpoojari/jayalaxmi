from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Initialize SQLAlchemy instance
db = SQLAlchemy()

# User model for storing registered user details
class User(db.Model):
    # Primary key (unique identifier for each user)
    id = db.Column(db.Integer, primary_key=True)
    # User's full name (required)
    name = db.Column(db.String(120), nullable=False)
    # User's email (must be unique and required)
    email = db.Column(db.String(120), unique=True, nullable=False)
    # Hashed password (stored securely, required)
    password_hash = db.Column(db.String(256), nullable=False)
    # Timestamp when the account was created (default: current time)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Feedback model for storing customer feedback
class Feedback(db.Model):
    # Primary key (unique identifier for each feedback entry)
    id = db.Column(db.Integer, primary_key=True)
    # Name of the person giving feedback (required)
    name = db.Column(db.String(120), nullable=False)
    # Email of the person giving feedback (required)
    email = db.Column(db.String(120), nullable=False)
    # Feedback message (required, stored as text)
    message = db.Column(db.Text, nullable=False)
    # Timestamp when the feedback was submitted (default: current time)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)