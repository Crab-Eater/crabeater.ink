from flask import render_template, flash, redirect, url_for, request
from flask_login import current_user, login_user, logout_user, login_required
from app import app, db
from app.forms import LoginForm, AskboxForm
from app.models import User, AskboxPost, BlogPost
import sqlalchemy as sa


@app.route('/', methods=['GET', 'POST'])
@app.route('/index', methods=['GET', 'POST'])
def index():
    form = AskboxForm()
    if form.validate_on_submit():
        author = form.author.data if form.author.data else "Anonymous"
        ask = AskboxPost(message=form.message.data, author=author)
        db.session.add(ask)
        db.session.commit()
        flash("Submission received. Thank you!")
        return redirect(url_for('index'))

    return render_template('index.html', title='Home', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = LoginForm()

    if form.validate_on_submit():
        username = form.username.data
        user = db.session.scalar(sa.select(User).where(User.username == username))
        if user is None:
            flash("That user does not exist.")
            return redirect(url_for('login'))
        if not user.check_password(form.password.data):
            flash("Incorrect password.")
            return redirect(url_for('login'))

        login_user(user, remember=True)
        return redirect(url_for('index'))
    
    return render_template("login.html", title="Log In", form=form)

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/logs')
@login_required
def logs():
    logs = db.session.query(AskboxPost).all()
    return render_template("logs.html", title="Logs", logs=logs)

@app.route('/blog')
def blog():
    posts = db.session.query(BlogPost).order_by(BlogPost.timestamp.desc()).all()
    return render_template("blog.html", title="Blog", posts=posts)

