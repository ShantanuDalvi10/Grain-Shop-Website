from sqlalchemy.exc import IntegrityError

from models import db,User
from werkzeug.security import generate_password_hash,check_password_hash

def register_user(email,password):
    """This function is used to register new user"""
    email = (email or "").strip()
    if not email or not password:
        raise ValueError("All fields are required.")


    existing_user = db.session.execute(
        db.select(User).filter(User.email==email)
    ).scalar_one_or_none()
    if existing_user:
        raise ValueError("Email already exists.")

    hash_password = generate_password_hash(password=password)

    new_user = User(email=email,password=hash_password)

    try:
        db.session.add(new_user)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        raise ValueError("Email already exists.")
    except Exception:
        db.session.rollback()
        raise


def authenticate_user(email,password):
    """This function is used to authenticate a user"""
    email = (email or "").strip()
    if not email or not password:
        raise ValueError("All fields are required.")

    existing_user = db.session.execute(
        db.select(User).filter(User.email==email)
    ).scalar_one_or_none()
    if not existing_user:
        raise ValueError("Invalid email or password")

    correct_password = check_password_hash(existing_user.password,password)
    if not correct_password:
        raise ValueError("Invalid email or password")

    return existing_user

