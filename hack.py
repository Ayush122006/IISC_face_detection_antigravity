import os
import sqlalchemy
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from werkzeug.security import generate_password_hash, check_password_hash # For password hashing

# *** IMPORTANT: Replace with your actual database credentials ***
# NEVER hardcode these in production! Use environment variables or a more secure secret management solution.
DB_USER = os.environ.get("DB_USER")
DB_PASS = os.environ.get("DB_PASS")
DB_NAME = os.environ.get("DB_NAME")
DB_HOST = os.environ.get("DB_HOST") # or DB_SOCKET, depending on your Cloud SQL setup


# SQLAlchemy setup
engine = create_engine(f"mysql+mysqlconnector://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}")
Base = declarative_base()

# Define the User model
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String(80), unique=True, nullable=False)
    # NEVER store passwords directly.  Always hash them!
    password_hash = Column(String(120), nullable=False)
    email = Column(String(120), unique=True, nullable=False)  # Add email for better security
    created_at = Column(DateTime)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

Base.metadata.create_all(engine) # Create the database table

# Session management (use a context manager for proper resource cleanup)
Session = sessionmaker(bind=engine)

def register_user(username, password, email):
    with Session() as session:
        new_user = User(username=username, email=email)
        new_user.set_password(password)
        session.add(new_user)
        session.commit()
        return new_user.id

def login(username, password):
    with Session() as session:
        user = session.query(User).filter_by(username=username).first()
        if user and user.check_password(password):
            return user.id # Or return a user object
        return None

# Example Usage (Replace with your website's login/registration logic)
# Remember to handle errors appropriately in a production environment!
# register_user("testuser", "securepassword", "test@example.com")
# user_id = login("testuser", "securepassword")
# print(f"Logged in user ID: {user_id}")

x``