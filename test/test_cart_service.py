import pytest
from models import db,Cart,Product
from services.cart_services import add_to_cart,get_cart_items

def test_add_to_cart(user,product):
    add_to_cart(user_id=user.id,product_id=product.id)

    cart_row = db.session.execute(
        db.select(Cart).where(Cart.user_id==user.id, Cart.product_id==product.id)
    ).scalar_one_or_none()

    assert cart_row is not None
    assert cart_row.quantity==1
    assert db.session.get(Product,product.id).stock == 4

def test_add_to_cart_out_of_stock(user,product):
    product.stock = 0
    db.session.commit()
    with pytest.raises(ValueError,match="Out of Stock"):
        add_to_cart(user.id,product.id)
    assert get_cart_items(user.id)==[]
    assert db.session.get(Product,product.id).stock==0

def test_add_item_twice(user,product):
    add_to_cart(user.id,product.id)
    add_to_cart(user.id, product.id)
    items = get_cart_items(user.id)
    assert len(items) == 1
    assert items[0].quantity == 2
    assert db.session.get(Product,product.id).stock == 3


