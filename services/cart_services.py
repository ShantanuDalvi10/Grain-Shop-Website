from models import db,Product,Cart
from sqlalchemy.exc import IntegrityError

def add_to_cart(user_id,product_id):
    """This function is used to add items into the cart"""
    product = db.session.get(Product,product_id)
    if product is None:
        raise ValueError("Product not found.")
    try:
        result = db.session.execute(
            db.update(Product).where(Product.id==product_id,Product.stock>0).
            values(stock=Product.stock - 1)
        )
        if result.rowcount == 0:
            raise ValueError("Out of Stock")
        cart_item = db.session.execute(
            db.select(Cart).filter(Cart.product_id==product_id,Cart.user_id==user_id)
        ).scalar_one_or_none()
        if cart_item:
            cart_item.quantity = cart_item.quantity + 1
        else:
            cart_item = Cart(user_id=user_id,product_id=product_id,quantity=1)
            db.session.add(cart_item)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        raise ValueError("Could not add the item to the cart. Please try again.")
    except Exception:
        db.session.rollback()
        raise

def get_cart_items(user_id):
    """This function is used to get items that is added py particular
    user into cart , it is retrieve using cart table. """
    return db.session.execute(
        db.select(Cart).filter(Cart.user_id==user_id).order_by(Cart.id.asc())
    ).scalars().all()

def remove_cart_items(user_id,cart_item_id):
    """Used to remove item from cart item based on user id and cart item id"""
    cart_item = db.session.get(Cart,cart_item_id)

    if cart_item is None or cart_item.user_id != user_id:
        raise ValueError("Product not found.")

    try:
        db.session.execute(
            db.update(Product).where(Product.id == cart_item.product_id).
            values(stock = Product.stock + 1)
        )
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
        else:
            db.session.delete(cart_item)
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
