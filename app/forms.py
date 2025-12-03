from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, PasswordField, SubmitField
from wtforms.validators import DataRequired

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField("Log in!")

class AskboxForm(FlaskForm):
    message = TextAreaField('message', description="Enter a message.", validators=[DataRequired()])
    author = StringField('author')
    submit = SubmitField("Submit!")