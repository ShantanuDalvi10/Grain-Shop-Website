from app import app
from models import Product, Cart,db
from services.cart_services import add_to_cart,get_cart_items
from services.payment_service import create_checkout_session

PRODUCT_ID = 1
USER_ID = 1

with app.app_context():
    # product = db.session.get(Product, PRODUCT_ID)
    #
    # print("Stock before:", product.stock)
    # add_to_cart(USER_ID,PRODUCT_ID)
    # print("Stock after:", product.stock)
    #
    # cart_item = db.session.execute(
    #     db.select(Cart).where(Cart.user_id==USER_ID,Cart.product_id==PRODUCT_ID)
    # ).scalar_one_or_none()
    #
    # print("cart quantity; ",cart_item.quantity)

    # for item in get_cart_items(USER_ID):
    #     print(item.product.product_name, item.product.price, item.quantity)

    for item in get_cart_items(1):
        print("cart row id:", item.id, "| user_id:", item.user_id, "|", item.product.product_name, "x", item.quantity)

    url = create_checkout_session(
        user_id=1,
        cart_item_id=1,
        success_url="http://127.0.0.1:5000/payment-success?session_id={CHECKOUT_SESSION_ID}",
        cancel_url="http://127.0.0.1:5000/payment-cancel",
    )
    print(url)