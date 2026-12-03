from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import UniqueConstraint
from flask_login import UserMixin
db = SQLAlchemy()

class User(UserMixin,db.Model):
    __tablename__ ="users"
    id = db.Column(db.Integer,primary_key=True)
    email = db.Column(db.String(100),unique=True,nullable=False)
    password = db.Column(db.String(512),nullable=False)
    cart = db.relationship("Cart",back_populates="user")

class Product(db.Model):
    __tablename__="products"
    id = db.Column(db.Integer,primary_key=True)
    product_name = db.Column(db.String(50),nullable=False)
    image_url = db.Column(db.String(255),nullable=False)
    price = db.Column(db.Numeric(10,2),nullable=False)
    stock = db.Column(db.Integer,default=0,nullable=False)
    cart = db.relationship("Cart",back_populates="product")

class Cart(db.Model):
    __tablename__="cart"
    __table_args__= ( UniqueConstraint("user_id", "product_id", name="unique_user_product"), )
    id = db.Column(db.Integer,primary_key=True)
    product_id = db.Column(db.Integer,db.ForeignKey("products.id"),nullable=False)
    user_id = db.Column(db.Integer,db.ForeignKey("users.id"),nullable=False)
    quantity = db.Column(db.Integer,default=1,nullable=False)
    user = db.relationship("User",back_populates="cart")
    product = db.relationship("Product",back_populates="cart")


class Completed_Payment(db.Model):
    __tablename__="completed_payment"
    id = db.Column(db.Integer,primary_key=True)
    stripe_session_id = db.Column(db.String(255),unique=True,nullable=False)
    user_id = db.Column(db.Integer,db.ForeignKey("users.id"),nullable=False)

