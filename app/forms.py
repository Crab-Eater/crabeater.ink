from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileRequired, FileAllowed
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

class BlogPostForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired()])
    body = TextAreaField('Body', validators=[DataRequired()])
    submit = SubmitField("Post!")

class GalleryPostForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired()])
    image = FileField('Image', validators=[FileRequired(), FileAllowed(['jpg', 'png', 'gif'], 'Images only!')])
    description = TextAreaField('Description', validators=[DataRequired()])
    submit = SubmitField("Upload!")