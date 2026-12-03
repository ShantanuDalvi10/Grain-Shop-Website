import os
import pytest

os.environ["DATABASE_URL"] = "sqlite:///:memory:"
os.environ["STRIPE_SECRET_KEY"] = "sk_test_dummy"
os.environ.setdefault("SECRET_KEY", "test-secret")

from app import app as test_app
from models import db,User,Product

@pytest.fixture
def app():
    assert test_app.config["SQLALCHEMY_DATABASE_URI"] == "sqlite:///:memory:"
    test_app.config["TESTING"] = True
    with test_app.app_context():
        db.create_all()
        yield test_app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def user(app):
    test_user = User(email="tanu@gmail.com",password="yytt79797")
    db.session.add(test_user)
    db.session.commit()
    return test_user


@pytest.fixture
def product(app):
    test_product = Product(product_name="Wheat (1Kg)", image_url="wheat.jpg", price=120, stock=5)
    db.session.add(test_product)
    db.session.commit()
    return test_product
