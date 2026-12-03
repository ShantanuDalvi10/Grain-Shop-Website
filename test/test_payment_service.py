from unittest.mock import patch
from services.cart_services import add_to_cart,get_cart_items
from services.payment_service import create_checkout_session,purchase_item
from models import db,Product
import pytest

def test_create_checkout_session(user,product):
    add_to_cart(user.id,product.id)
    cart_items = get_cart_items(user.id)[0]
    with patch("services.payment_service.stripe.checkout.Session.create") as test_create_session:
        test_create_session.return_value.url = "https://fake_stripe.test/pay"

        url = create_checkout_session(
            user_id=user.id,cart_item_id=cart_items.id,
            success_url="http://success",cancel_url="http://cancel"
        )

    assert url == "https://fake_stripe.test/pay"

    sent_info = test_create_session.call_args.kwargs
    assert sent_info['line_items'][0]["price_data"]["unit_amount"] == 120 * 100
    assert sent_info["line_items"][0]["quantity"] == 1
    assert sent_info["metadata"]['user_id'] == str(user.id)


def test_purchase_item(user,product):
    add_to_cart(user.id,product.id)
    cart_item = get_cart_items(user_id=user.id)[0]

    with patch("services.payment_service.stripe.checkout.Session.retrieve") as test_retrieve:
        test_retrieve.return_value.payment_status = "paid"
        test_retrieve.return_value.metadata = {"user_id":str(user.id),
                                               "cart_item_id":str(cart_item.id),
                                               "quantity":"1"}
        purchase_item(user.id,"oej0055")
    assert get_cart_items(user.id) == []
    assert db.session.get(Product,product.id).stock == 5

def test_purchase_item_double_processing(user,product):
    add_to_cart(user.id, product.id)
    cart_item = get_cart_items(user_id=user.id)[0]

    with patch("services.payment_service.stripe.checkout.Session.retrieve") as test_retrieve:
        test_retrieve.return_value.payment_status = "paid"
        test_retrieve.return_value.metadata = {"user_id": str(user.id),
                                               "cart_item_id": str(cart_item.id),
                                               "quantity": "1"}
        purchase_item(user.id, "oej0055")

        add_to_cart(user.id,product.id)
        with pytest.raises(ValueError,match="Payment already done."):
            purchase_item(user.id,"oej0055")
    assert len(get_cart_items(user.id))==1
    assert db.session.get(Product,product.id).stock == 4