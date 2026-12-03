import stripe
from flask import current_app
from stripe import StripeError

from models import db, Cart, Product,Completed_Payment


def create_checkout_session(user_id,cart_item_id,success_url,cancel_url):
    cart_item = db.session.get(Cart,cart_item_id)

    if cart_item is None or cart_item.user_id != user_id:
        raise ValueError("Item not found in cart.")

    stripe.api_key = current_app.config["STRIPE_SECRET_KEY"]
    product = cart_item.product

    try:
        session = stripe.checkout.Session.create(
            mode="payment",
            line_items = [
                {
                    "price_data":{
                        "currency":"inr",
                        "product_data":{"name":product.product_name},
                        "unit_amount":int(product.price * 100)
                    },
                    "quantity":cart_item.quantity,
                }
            ],
            success_url=success_url,cancel_url=cancel_url,
            metadata={
                "cart_item_id":str(cart_item.id),
                "user_id":str(user_id),
                "quantity":str(cart_item.quantity),
            },
        )
    except stripe.StripeError:
        current_app.logger.exception("checkout session is not created.")
        raise ValueError("Could not start the payment. Please try again.")
    return session.url


def purchase_item(user_id,session_id):
    stripe.api_key = current_app.config["STRIPE_SECRET_KEY"]

    try:
        session = stripe.checkout.Session.retrieve(session_id)
    except StripeError:
        current_app.logger.exception("Couldn't retrieve the session.")
        raise ValueError("Couldn't verify the payment.")

    if session.payment_status != "paid":
        raise ValueError("Payment was not completed")

    payment_already_done = db.session.execute(
        db.select(Completed_Payment).where(Completed_Payment.stripe_session_id==session_id)
    ).scalar_one_or_none()
    if payment_already_done:
        raise ValueError("Payment already done.")

    try:
        paid_user_id = int(session.metadata["user_id"])
        cart_item_id = int(session.metadata["cart_item_id"])
        paid_quantity = int(session.metadata["quantity"])
    except ValueError:
        raise ValueError("Could not verify payment")

    if paid_user_id != user_id:
        raise ValueError("This payment do not belong to you.")

    cart_item = db.session.get(Cart,cart_item_id)
    if cart_item is None or cart_item.user_id != user_id:
        raise ValueError("Payment already processed")

    try:
        db.session.execute(
            db.update(Product).where(Product.id==cart_item.product_id).
            values(stock=Product.stock + paid_quantity )
        )

        if cart_item.quantity > paid_quantity:
            cart_item.quantity -= paid_quantity
        else:
            db.session.delete(cart_item)

        db.session.add(Completed_Payment(stripe_session_id=session_id,
                                         user_id=user_id))
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise



