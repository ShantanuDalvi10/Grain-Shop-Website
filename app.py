import os
from dotenv import load_dotenv
from flask import Flask,redirect,url_for
from config import Config
from models import db,User
from flask_login import LoginManager
from routes.auth_routes import auth
from routes.dashboard_routes import dash
from routes.payment_routes import pay
from limiter import limiter

load_dotenv()

login_manager = LoginManager()

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
limiter.init_app(app)
login_manager.init_app(app)
login_manager.login_view = "auth.login"

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User,int(user_id))

with app.app_context():
    db.create_all()

app.register_blueprint(auth)
app.register_blueprint(dash)
app.register_blueprint(pay)

@app.route("/")
def home():
    return redirect(url_for("auth.login"))


if __name__=="__main__":
    app.run(debug=os.environ.get("DEBUG")=="1")
