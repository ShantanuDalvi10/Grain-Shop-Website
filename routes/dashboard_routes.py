from flask import Blueprint,flash,redirect,url_for,current_app,render_template
from flask_login import login_required,current_user
from services.dashboard_services import get_all_products
from services.cart_services import add_to_cart,get_cart_items,remove_cart_items

dash = Blueprint("dash",__name__)

@dash.route("/dashboard",methods=["GET"])
@login_required
def dashboard():
    """Used to display the dashboard template"""
    products = get_all_products()
    cart_items = get_cart_items(current_user.id)
    return render_template("dashboard.html",products=products,cart_items=cart_items)

@dash.route("/add-to-cart/<int:product_id>",methods=["POST"])
@login_required
def add_item_to_cart(product_id):
    """route to add items into cart using related service function"""
    user_id = current_user.id
    try:
        add_to_cart(user_id=user_id,product_id=product_id)
        flash("Added to cart.","success")
    except ValueError as error:
        flash(str(error),"error")
    except Exception:
        current_app.logger.exception("Problem in adding item to cart.")
        flash("Item is not added to cart.","error")
    return redirect(url_for("dash.dashboard"))

@dash.route("/remove/<int:cart_item_id>",methods=["POST"])
@login_required
def remove_from_cart(cart_item_id):
    """Route handles the remove item from the cart"""
    user_id = current_user.id
    try:
        remove_cart_items(user_id=user_id,cart_item_id=cart_item_id)
        flash("Item removed from the cart.","success")
        return redirect(url_for("dash.dashboard"))
    except ValueError as error:
        flash(str(error),"error")
    except Exception:
        current_app.logger.exception("There is problem in removing item from cart.")
        flash("Item couldn't be removed.Please try again.","error")
    return redirect(url_for("dash.dashboard"))