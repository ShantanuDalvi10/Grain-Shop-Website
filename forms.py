from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,SubmitField
from wtforms.validators import DataRequired,Email,Length,EqualTo


class RegistrationForm(FlaskForm):
    email = StringField(label="Email",validators=[DataRequired(),Email(message="Invalid Email Address."),Length(max=90,message="Email is too long.")])
    password = PasswordField(label="Password",validators=[DataRequired(),Length(min=8,max=50,message="Password must be between 8 and 50 characters")])
    confirm_password = PasswordField(label="Confirm Password",validators=[DataRequired(),
                                                                          EqualTo("password",message="Passwords must be equal.")])
    submit = SubmitField(label="Register")

class LoginForm(FlaskForm):
    email = StringField(label="Email",validators=[DataRequired(),Email(message="Invalid Email Address."),Length(max=90,message="Email is too long.")])
    password = PasswordField(label="Password", validators=[DataRequired()])
    submit = SubmitField(label="Login")