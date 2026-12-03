from flask import Blueprint,flash,redirect,url_for,current_app,render_template
from forms import RegistrationForm,LoginForm
from services.auth_services import register_user,authenticate_user
from flask_login import login_required,logout_user,login_user
from limiter import limiter

auth = Blueprint("auth",__name__)

@auth.route("/register",methods=["GET","POST"])
@limiter.limit("3 per minute",methods=["POST"])
def register():
    """This route is used to render register template and call service
    function associated with it"""
    form = RegistrationForm()
    if form.validate_on_submit():
        email = form.email.data
        password = form.password.data

        try:
            register_user(email=email,password=password)
            flash("Registration Successful.","success")
            return redirect(url_for("auth.login"))
        except ValueError as error:
            flash(str(error),"error")
        except Exception:
            current_app.logger.exception("Problem in user registration.")
            flash("There is some problem in user registration.","error")

    return render_template("register.html",form=form)

@auth.route("/login",methods=["GET","POST"])
@limiter.limit("5 per minute",methods=["POST"])
def login():
    """Used to render login template and call service function associated with it"""
    form = LoginForm()
    if form.validate_on_submit():
        email = form.email.data.strip()
        password = form.password.data

        try:
            user = authenticate_user(email=email,password=password)
            login_user(user)
            flash("Login Successful","success")
            return redirect(url_for("dash.dashboard"))
        except ValueError as error:
            flash(str(error),"error")
        except Exception:
            current_app.logger.exception("Problem in user authentication.")
            flash("There is a problem in user authentication.")
    return render_template("login.html",form=form)

@auth.route("/logout",methods=["POST"])
@login_required
def logout():
    """Used to logout the user"""
    logout_user()
    flash("User successfully logged out","success")
    return redirect(url_for("auth.login"))

    
