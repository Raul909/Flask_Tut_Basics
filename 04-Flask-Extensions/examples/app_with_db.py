"""
Flask Extensions Demo - Complete Application
Demonstrates Flask-SQLAlchemy, Flask-WTF, Flask-Login integration.

Usage:
    pip install flask flask-sqlalchemy flask-login flask-wtf
    python app_with_db.py

Then visit http://localhost:5000
"""

from datetime import datetime
from flask import Flask, render_template, redirect, url_for, flash, request
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, TextAreaField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo, ValidationError
from werkzeug.security import generate_password_hash, check_password_hash

# ============================================
# APP CONFIGURATION
# ============================================

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///demo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'info'


# ============================================
# MODELS
# ============================================

class User(UserMixin, db.Model):
    """User model with authentication methods."""
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship
    posts = db.relationship('Post', backref='author', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'


class Post(db.Model):
    """Blog post model."""
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    
    def __repr__(self):
        return f'<Post {self.title}>'


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ============================================
# FORMS
# ============================================

class RegistrationForm(FlaskForm):
    """User registration form."""
    
    username = StringField('Username', validators=[
        DataRequired(),
        Length(min=3, max=20)
    ])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[
        DataRequired(),
        Length(min=6)
    ])
    confirm_password = PasswordField('Confirm Password', validators=[
        DataRequired(),
        EqualTo('password', message='Passwords must match')
    ])
    submit = SubmitField('Register')
    
    def validate_username(self, field):
        if User.query.filter_by(username=field.data).first():
            raise ValidationError('Username already taken')
    
    def validate_email(self, field):
        if User.query.filter_by(email=field.data).first():
            raise ValidationError('Email already registered')


class LoginForm(FlaskForm):
    """User login form."""
    
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Login')


class PostForm(FlaskForm):
    """Create/edit post form."""
    
    title = StringField('Title', validators=[DataRequired(), Length(max=200)])
    content = TextAreaField('Content', validators=[DataRequired()])
    submit = SubmitField('Publish')


# ============================================
# ROUTES
# ============================================

@app.route('/')
def index():
    """Home page with recent posts."""
    posts = Post.query.order_by(Post.created_at.desc()).limit(10).all()
    return render_template('index.html', posts=posts)


@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration."""
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Account created! Please log in.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login."""
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)
            next_page = request.args.get('next')
            flash('Welcome back!', 'success')
            return redirect(next_page or url_for('index'))
        flash('Invalid email or password', 'danger')
    
    return render_template('login.html', form=form)


@app.route('/logout')
@login_required
def logout():
    """User logout."""
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))


@app.route('/post/new', methods=['GET', 'POST'])
@login_required
def new_post():
    """Create a new post."""
    form = PostForm()
    if form.validate_on_submit():
        post = Post(
            title=form.title.data,
            content=form.content.data,
            author=current_user
        )
        db.session.add(post)
        db.session.commit()
        flash('Post created!', 'success')
        return redirect(url_for('index'))
    
    return render_template('new_post.html', form=form)


@app.route('/post/<int:post_id>')
def view_post(post_id):
    """View a single post."""
    post = Post.query.get_or_404(post_id)
    return render_template('view_post.html', post=post)


@app.route('/dashboard')
@login_required
def dashboard():
    """User dashboard."""
    user_posts = Post.query.filter_by(author=current_user).order_by(Post.created_at.desc()).all()
    return render_template('dashboard.html', posts=user_posts)


# ============================================
# SIMPLE INLINE TEMPLATES (for demo purposes)
# ============================================

# In a real app, these would be in separate template files

BASE_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Flask Demo</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: Arial, sans-serif; line-height: 1.6; background: #f4f4f4; }
        .container { max-width: 800px; margin: 0 auto; padding: 20px; }
        nav { background: #333; color: #fff; padding: 1rem; }
        nav a { color: #fff; text-decoration: none; margin-right: 1rem; }
        nav a:hover { text-decoration: underline; }
        .card { background: #fff; padding: 1rem; margin: 1rem 0; border-radius: 5px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
        .form-group { margin-bottom: 1rem; }
        .form-group label { display: block; margin-bottom: 0.5rem; }
        .form-group input, .form-group textarea { width: 100%; padding: 0.5rem; border: 1px solid #ddd; border-radius: 4px; }
        .btn { background: #333; color: #fff; padding: 0.5rem 1rem; border: none; border-radius: 4px; cursor: pointer; }
        .btn:hover { background: #555; }
        .flash { padding: 1rem; margin: 1rem 0; border-radius: 4px; }
        .flash.success { background: #d4edda; color: #155724; }
        .flash.danger { background: #f8d7da; color: #721c24; }
        .flash.info { background: #cce5ff; color: #004085; }
        .error { color: #dc3545; font-size: 0.875rem; }
    </style>
</head>
<body>
    <nav>
        <a href="{{ url_for('index') }}">Home</a>
        {% if current_user.is_authenticated %}
            <a href="{{ url_for('new_post') }}">New Post</a>
            <a href="{{ url_for('dashboard') }}">Dashboard</a>
            <a href="{{ url_for('logout') }}">Logout ({{ current_user.username }})</a>
        {% else %}
            <a href="{{ url_for('login') }}">Login</a>
            <a href="{{ url_for('register') }}">Register</a>
        {% endif %}
    </nav>
    <div class="container">
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% for category, message in messages %}
                <div class="flash {{ category }}">{{ message }}</div>
            {% endfor %}
        {% endwith %}
        {% block content %}{% endblock %}
    </div>
</body>
</html>
'''

@app.route('/templates/<template_name>')
def serve_template(template_name):
    """This is just for demo - normally templates are files."""
    pass


# Create templates dynamically for this demo
import os
os.makedirs('templates', exist_ok=True)

with open('templates/base.html', 'w') as f:
    f.write(BASE_TEMPLATE)

with open('templates/index.html', 'w') as f:
    f.write('''{% extends "base.html" %}
{% block content %}
<h1>Welcome to Flask Demo</h1>
<p>A simple blog demonstrating Flask extensions.</p>

<h2>Recent Posts</h2>
{% if posts %}
    {% for post in posts %}
    <div class="card">
        <h3><a href="{{ url_for('view_post', post_id=post.id) }}">{{ post.title }}</a></h3>
        <p>{{ post.content[:200] }}...</p>
        <small>By {{ post.author.username }} on {{ post.created_at.strftime('%Y-%m-%d') }}</small>
    </div>
    {% endfor %}
{% else %}
    <p>No posts yet. <a href="{{ url_for('new_post') }}">Create one!</a></p>
{% endif %}
{% endblock %}
''')

with open('templates/register.html', 'w') as f:
    f.write('''{% extends "base.html" %}
{% block content %}
<div class="card">
    <h1>Register</h1>
    <form method="POST">
        {{ form.hidden_tag() }}
        <div class="form-group">
            {{ form.username.label }}
            {{ form.username() }}
            {% for error in form.username.errors %}<span class="error">{{ error }}</span>{% endfor %}
        </div>
        <div class="form-group">
            {{ form.email.label }}
            {{ form.email() }}
            {% for error in form.email.errors %}<span class="error">{{ error }}</span>{% endfor %}
        </div>
        <div class="form-group">
            {{ form.password.label }}
            {{ form.password() }}
            {% for error in form.password.errors %}<span class="error">{{ error }}</span>{% endfor %}
        </div>
        <div class="form-group">
            {{ form.confirm_password.label }}
            {{ form.confirm_password() }}
            {% for error in form.confirm_password.errors %}<span class="error">{{ error }}</span>{% endfor %}
        </div>
        {{ form.submit(class="btn") }}
    </form>
    <p style="margin-top:1rem;">Already have an account? <a href="{{ url_for('login') }}">Login</a></p>
</div>
{% endblock %}
''')

with open('templates/login.html', 'w') as f:
    f.write('''{% extends "base.html" %}
{% block content %}
<div class="card">
    <h1>Login</h1>
    <form method="POST">
        {{ form.hidden_tag() }}
        <div class="form-group">
            {{ form.email.label }}
            {{ form.email() }}
        </div>
        <div class="form-group">
            {{ form.password.label }}
            {{ form.password() }}
        </div>
        <div class="form-group">
            {{ form.remember() }} {{ form.remember.label }}
        </div>
        {{ form.submit(class="btn") }}
    </form>
    <p style="margin-top:1rem;">Don't have an account? <a href="{{ url_for('register') }}">Register</a></p>
</div>
{% endblock %}
''')

with open('templates/new_post.html', 'w') as f:
    f.write('''{% extends "base.html" %}
{% block content %}
<div class="card">
    <h1>Create New Post</h1>
    <form method="POST">
        {{ form.hidden_tag() }}
        <div class="form-group">
            {{ form.title.label }}
            {{ form.title() }}
        </div>
        <div class="form-group">
            {{ form.content.label }}
            {{ form.content(rows=10) }}
        </div>
        {{ form.submit(class="btn") }}
    </form>
</div>
{% endblock %}
''')

with open('templates/view_post.html', 'w') as f:
    f.write('''{% extends "base.html" %}
{% block content %}
<div class="card">
    <h1>{{ post.title }}</h1>
    <p><small>By {{ post.author.username }} on {{ post.created_at.strftime('%B %d, %Y') }}</small></p>
    <hr style="margin: 1rem 0;">
    <div>{{ post.content }}</div>
</div>
<a href="{{ url_for('index') }}">&larr; Back to Home</a>
{% endblock %}
''')

with open('templates/dashboard.html', 'w') as f:
    f.write('''{% extends "base.html" %}
{% block content %}
<h1>Dashboard</h1>
<p>Welcome, {{ current_user.username }}!</p>

<h2>Your Posts</h2>
{% if posts %}
    {% for post in posts %}
    <div class="card">
        <h3><a href="{{ url_for('view_post', post_id=post.id) }}">{{ post.title }}</a></h3>
        <small>{{ post.created_at.strftime('%Y-%m-%d') }}</small>
    </div>
    {% endfor %}
{% else %}
    <p>You haven't created any posts yet.</p>
{% endif %}
<a href="{{ url_for('new_post') }}" class="btn" style="display:inline-block;margin-top:1rem;">Create New Post</a>
{% endblock %}
''')


# ============================================
# MAIN
# ============================================

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    
    print("=" * 60)
    print("Flask Extensions Demo")
    print("=" * 60)
    print("\nFeatures demonstrated:")
    print("  - Flask-SQLAlchemy (Database)")
    print("  - Flask-Login (Authentication)")
    print("  - Flask-WTF (Forms)")
    print("\nVisit: http://localhost:5000")
    print("=" * 60)
    
    app.run(debug=True)
