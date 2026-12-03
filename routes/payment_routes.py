from flask import Blueprint,flash,redirect,url_for,current_app,request
from flask_login import login_required,current_user
from services.payment_service import create_checkout_session,purchase_item

pay = Blueprint("pay",__name__)

@pay.route("/buy/<int:cart_item_id>",methods=["POST"])
@login_required
def buy_item(cart_item_id):
    """This route is used to create a session for payment when user clicks buy button
    and it calls the create_checkout_session service from payment_service"""

    cancel_url = url_for("pay.payment_cancel",_external=True)
    success_url = url_for("pay.payment_success",_external=True) + "?session_id={CHECKOUT_SESSION_ID}"
    try:
        checkout_url = create_checkout_session(user_id=current_user.id,cart_item_id=cart_item_id,
                                               success_url=success_url,cancel_url=cancel_url)
        return redirect(checkout_url, code=303)
    except ValueError as error:
        flash(str(error),"error")
    except Exception:
        current_app.logger.exception("Problem in starting the payment.")
        flash("Could not start the payment. Please try again.", "error")
    return redirect(url_for("dash.dashboard"))

@pay.route("/payment_success",methods=["GET"])
@login_required
def payment_success():
    """This route is used to check whether payment is successful or not based on session id
    and it calls purchase_item function from the payment service"""

    session_id = request.args.get("session_id")
    if not session_id:
        flash("There is missing information.","error")
        return redirect(url_for("dash.dashboard"))
    try:
        purchase_item(user_id=current_user.id,session_id=session_id)
        flash("Payment Successful","success")
        return redirect(url_for("dash.dashboard"))
    except ValueError as error:
        flash(str(error),"error")
    except Exception:
        current_app.logger.exception("Something went wrong during payment process")
        flash("Something went wrong during the purchase","error")
    return redirect(url_for("dash.dashboard"))

@pay.route("/payment_cancel",methods=["GET"])
@login_required
def payment_cancel():
    """When user cancel the payment process then it redirect to dashboard and flash
    the Payment Canceled message."""

    flash("Payment Canceled.","error")
    return redirect(url_for("dash.dashboard"))
