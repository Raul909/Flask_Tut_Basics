# 📕 Chapter 4: Flask Extensions

<p align="center">
  <img src="https://img.shields.io/badge/Flask-Extensions-black?style=for-the-badge&logo=flask" alt="Flask Extensions Badge"/>
</p>

> **🎯 Goal:** Extend Flask's capabilities with powerful extensions for databases, forms, authentication, and more.

---

## 📋 Table of Contents

- [Why Extensions?](#-why-extensions)
- [Flask-SQLAlchemy (Database)](#-flask-sqlalchemy-database)
- [Flask-WTF (Forms)](#-flask-wtf-forms)
- [Flask-Login (Authentication)](#-flask-login-authentication)
- [Flask-Migrate (Migrations)](#-flask-migrate-migrations)
- [Blueprints (Code Organization)](#-blueprints-code-organization)
- [Flask-RESTful (APIs)](#-flask-restful-apis)
- [Best Practices](#-best-practices)

---

## 🧩 Why Extensions?

Flask is a **microframework** - it provides the essentials and lets you add what you need. Extensions add functionality like:

```mermaid
flowchart TD
    Flask[🌶️ Flask Core] --> SQLAlchemy[📊 Database]
    Flask --> WTF[📝 Forms]
    Flask --> Login[🔐 Auth]
    Flask --> Migrate[🔄 Migrations]
    Flask --> RESTful[🌐 APIs]
    Flask --> Mail[📧 Email]
    Flask --> Cache[⚡ Caching]
    
    style Flask fill:#000000,color:#fff
    style SQLAlchemy fill:#306998,color:#fff
    style WTF fill:#306998,color:#fff
    style Login fill:#306998,color:#fff
    style Migrate fill:#306998,color:#fff
    style RESTful fill:#306998,color:#fff
    style Mail fill:#306998,color:#fff
    style Cache fill:#306998,color:#fff
```

### Popular Extensions

| Extension | Purpose |
|-----------|---------|
| **Flask-SQLAlchemy** | Database ORM |
| **Flask-WTF** | Form handling and validation |
| **Flask-Login** | User session management |
| **Flask-Migrate** | Database migrations |
| **Flask-RESTful** | REST API building |
| **Flask-Mail** | Email sending |
| **Flask-Caching** | Response caching |
| **Flask-CORS** | Cross-Origin Resource Sharing |

---

## 📊 Flask-SQLAlchemy (Database)

SQLAlchemy is Python's most popular ORM (Object-Relational Mapper). Flask-SQLAlchemy integrates it with Flask.

### Installation

```bash
pip install flask-sqlalchemy
```

### Setup

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize the extension
db = SQLAlchemy(app)
```

### Database URIs

| Database | URI Format |
|----------|------------|
| SQLite | `sqlite:///filename.db` |
| PostgreSQL | `postgresql://user:password@host:port/database` |
| MySQL | `mysql://user:password@host:port/database` |

### Defining Models

Models are Python classes that represent database tables:

```python
class User(db.Model):
    """User model - represents users table."""
    
    # Table name (optional, defaults to class name lowercase)
    __tablename__ = 'users'
    
    # Columns
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256))
    created_at = db.Column(db.DateTime, default=db.func.now())
    
    # Relationship (one-to-many with Post)
    posts = db.relationship('Post', backref='author', lazy=True)
    
    def __repr__(self):
        return f'<User {self.username}>'


class Post(db.Model):
    """Post model - represents posts table."""
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.now())
    
    # Foreign key
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    def __repr__(self):
        return f'<Post {self.title}>'
```

### Column Types

| Type | Python | Database |
|------|--------|----------|
| `db.Integer` | int | INTEGER |
| `db.String(n)` | str | VARCHAR(n) |
| `db.Text` | str | TEXT |
| `db.Boolean` | bool | BOOLEAN |
| `db.Float` | float | FLOAT |
| `db.DateTime` | datetime | DATETIME |
| `db.Date` | date | DATE |
| `db.LargeBinary` | bytes | BLOB |

### Creating Tables

```python
# Create all tables
with app.app_context():
    db.create_all()
```

### CRUD Operations

#### Create

```python
# Create a new user
user = User(username='alice', email='alice@example.com')
db.session.add(user)
db.session.commit()

# Create multiple
users = [
    User(username='bob', email='bob@example.com'),
    User(username='charlie', email='charlie@example.com')
]
db.session.add_all(users)
db.session.commit()
```

#### Read

```python
# Get all users
users = User.query.all()

# Get by primary key
user = User.query.get(1)  # Or: db.session.get(User, 1) in newer versions

# Filter
user = User.query.filter_by(username='alice').first()
user = User.query.filter(User.email.endswith('@example.com')).all()

# Order
users = User.query.order_by(User.created_at.desc()).all()

# Limit
users = User.query.limit(10).all()

# Pagination
page = User.query.paginate(page=1, per_page=20)
# page.items - list of users
# page.pages - total pages
# page.has_next, page.has_prev
```

#### Update

```python
user = User.query.get(1)
user.email = 'newemail@example.com'
db.session.commit()

# Bulk update
User.query.filter_by(status='inactive').update({'status': 'archived'})
db.session.commit()
```

#### Delete

```python
user = User.query.get(1)
db.session.delete(user)
db.session.commit()

# Bulk delete
User.query.filter_by(status='archived').delete()
db.session.commit()
```

### Relationships

```mermaid
erDiagram
    USER ||--o{ POST : writes
    USER ||--o{ COMMENT : writes
    POST ||--o{ COMMENT : has
    
    USER {
        int id PK
        string username
        string email
    }
    
    POST {
        int id PK
        string title
        text content
        int user_id FK
    }
    
    COMMENT {
        int id PK
        text content
        int user_id FK
        int post_id FK
    }
```

```python
# One-to-Many
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    posts = db.relationship('Post', backref='author', lazy=True)

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

# Usage
user = User.query.get(1)
user.posts  # List of user's posts
post.author  # The user who wrote the post
```

---

## 📝 Flask-WTF (Forms)

Flask-WTF provides integration with WTForms for form handling and validation.

### Installation

```bash
pip install flask-wtf
```

### Setup

```python
from flask import Flask
from flask_wtf import CSRFProtect

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'  # Required for CSRF

csrf = CSRFProtect(app)
```

### Creating Forms

```python
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, TextAreaField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo, ValidationError

class RegistrationForm(FlaskForm):
    """User registration form with validation."""
    
    username = StringField('Username', validators=[
        DataRequired(),
        Length(min=3, max=20, message='Username must be 3-20 characters')
    ])
    
    email = StringField('Email', validators=[
        DataRequired(),
        Email(message='Please enter a valid email')
    ])
    
    password = PasswordField('Password', validators=[
        DataRequired(),
        Length(min=8, message='Password must be at least 8 characters')
    ])
    
    confirm_password = PasswordField('Confirm Password', validators=[
        DataRequired(),
        EqualTo('password', message='Passwords must match')
    ])
    
    accept_tos = BooleanField('I accept the Terms of Service', validators=[
        DataRequired(message='You must accept the Terms of Service')
    ])
    
    submit = SubmitField('Register')
    
    # Custom validator
    def validate_username(self, field):
        user = User.query.filter_by(username=field.data).first()
        if user:
            raise ValidationError('Username already taken')


class LoginForm(FlaskForm):
    """User login form."""
    
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Login')


class PostForm(FlaskForm):
    """Create/edit post form."""
    
    title = StringField('Title', validators=[
        DataRequired(),
        Length(max=200)
    ])
    content = TextAreaField('Content', validators=[DataRequired()])
    submit = SubmitField('Publish')
```

### Common Validators

| Validator | Purpose |
|-----------|---------|
| `DataRequired()` | Field cannot be empty |
| `Email()` | Must be valid email |
| `Length(min, max)` | String length limits |
| `EqualTo('field')` | Must match another field |
| `NumberRange(min, max)` | Numeric range |
| `Regexp(pattern)` | Match regex pattern |
| `URL()` | Must be valid URL |
| `Optional()` | Field is optional |

### Using Forms in Views

```python
from flask import render_template, redirect, url_for, flash

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    
    if form.validate_on_submit():  # Checks if POST and valid
        # Create user
        user = User(
            username=form.username.data,
            email=form.email.data
        )
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        
        flash('Account created successfully!', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html', form=form)
```

### Form Template

```html
{% extends "base.html" %}

{% block content %}
<h1>Register</h1>

<form method="POST" novalidate>
    {{ form.hidden_tag() }}  <!-- CSRF token -->
    
    <div class="form-group">
        {{ form.username.label }}
        {{ form.username(class="form-control") }}
        {% if form.username.errors %}
            <div class="error">
                {% for error in form.username.errors %}
                    <span>{{ error }}</span>
                {% endfor %}
            </div>
        {% endif %}
    </div>
    
    <div class="form-group">
        {{ form.email.label }}
        {{ form.email(class="form-control") }}
        {% for error in form.email.errors %}
            <span class="error">{{ error }}</span>
        {% endfor %}
    </div>
    
    <div class="form-group">
        {{ form.password.label }}
        {{ form.password(class="form-control") }}
        {% for error in form.password.errors %}
            <span class="error">{{ error }}</span>
        {% endfor %}
    </div>
    
    <div class="form-group">
        {{ form.confirm_password.label }}
        {{ form.confirm_password(class="form-control") }}
        {% for error in form.confirm_password.errors %}
            <span class="error">{{ error }}</span>
        {% endfor %}
    </div>
    
    <div class="form-check">
        {{ form.accept_tos }}
        {{ form.accept_tos.label }}
    </div>
    
    {{ form.submit(class="btn btn-primary") }}
</form>
{% endblock %}
```

---

## 🔐 Flask-Login (Authentication)

Flask-Login provides user session management.

### Installation

```bash
pip install flask-login
```

### Setup

```python
from flask import Flask
from flask_login import LoginManager, UserMixin

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'  # Redirect to 'login' if not authenticated
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'info'
```

### User Model

```python
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class User(UserMixin, db.Model):
    """User model with authentication methods."""
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256))
    
    def set_password(self, password):
        """Hash and store password."""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verify password against hash."""
        return check_password_hash(self.password_hash, password)


# User loader callback - required by Flask-Login
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
```

### Login Flow

```mermaid
sequenceDiagram
    participant User
    participant Browser
    participant Flask
    participant Database
    
    User->>Browser: Enter credentials
    Browser->>Flask: POST /login
    Flask->>Database: Query user
    Database->>Flask: Return user
    Flask->>Flask: Verify password
    Flask->>Flask: login_user(user)
    Flask->>Browser: Set session cookie
    Browser->>User: Redirect to dashboard
```

### Authentication Views

```python
from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user

@app.route('/login', methods=['GET', 'POST'])
def login():
    # Redirect if already logged in
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)
            
            # Redirect to requested page or dashboard
            next_page = request.args.get('next')
            flash('Welcome back!', 'success')
            return redirect(next_page or url_for('dashboard'))
        
        flash('Invalid email or password', 'danger')
    
    return render_template('login.html', form=form)


@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))


@app.route('/dashboard')
@login_required  # Protects this route
def dashboard():
    return render_template('dashboard.html')
```

### Using `current_user`

```python
from flask_login import current_user

@app.route('/profile')
@login_required
def profile():
    # current_user is the logged-in user
    return render_template('profile.html', user=current_user)
```

```html
<!-- In templates -->
{% if current_user.is_authenticated %}
    <p>Hello, {{ current_user.username }}!</p>
    <a href="{{ url_for('logout') }}">Logout</a>
{% else %}
    <a href="{{ url_for('login') }}">Login</a>
{% endif %}
```

---

## 🔄 Flask-Migrate (Migrations)

Flask-Migrate handles database schema changes (adding/removing columns, tables, etc.).

### Installation

```bash
pip install flask-migrate
```

### Setup

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'

db = SQLAlchemy(app)
migrate = Migrate(app, db)
```

### Migration Workflow

```bash
# 1. Initialize migrations folder (only once)
flask db init

# 2. Generate migration after model changes
flask db migrate -m "Add user table"

# 3. Apply migration to database
flask db upgrade

# Rollback last migration
flask db downgrade
```

### Common Commands

| Command | Description |
|---------|-------------|
| `flask db init` | Create migrations folder |
| `flask db migrate -m "message"` | Generate migration |
| `flask db upgrade` | Apply migrations |
| `flask db downgrade` | Rollback one migration |
| `flask db history` | Show migration history |
| `flask db current` | Show current migration |

### Example Workflow

```python
# 1. Initial model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80))

# Run: flask db migrate -m "Create user table"
# Run: flask db upgrade

# 2. Later, add a column
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80))
    email = db.Column(db.String(120))  # NEW!

# Run: flask db migrate -m "Add email to user"
# Run: flask db upgrade
```

---

## 📦 Blueprints (Code Organization)

Blueprints organize your Flask app into modular components.

### Why Blueprints?

- 🧩 **Modularity**: Organize related routes together
- ♻️ **Reusability**: Share blueprints across apps
- 👥 **Team-friendly**: Different developers can work on different blueprints
- 📁 **Clean structure**: Easier to navigate large apps

### Creating a Blueprint

**auth/routes.py:**

```python
from flask import Blueprint, render_template, redirect, url_for

# Create blueprint
auth_bp = Blueprint(
    'auth',           # Name (used in url_for)
    __name__,         # Import name
    template_folder='templates',  # Blueprint-specific templates
    url_prefix='/auth'  # All routes prefixed with /auth
)

@auth_bp.route('/login')
def login():
    return render_template('auth/login.html')

@auth_bp.route('/register')
def register():
    return render_template('auth/register.html')

@auth_bp.route('/logout')
def logout():
    return redirect(url_for('main.index'))
```

### Registering Blueprints

**app.py:**

```python
from flask import Flask
from auth.routes import auth_bp
from main.routes import main_bp
from blog.routes import blog_bp

app = Flask(__name__)

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(main_bp)
app.register_blueprint(blog_bp, url_prefix='/blog')
```

### Project Structure with Blueprints

```
my_app/
├── app/
│   ├── __init__.py      # Application factory
│   │
│   ├── main/            # Main blueprint
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── templates/
│   │       └── main/
│   │           └── index.html
│   │
│   ├── auth/            # Auth blueprint
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   ├── forms.py
│   │   └── templates/
│   │       └── auth/
│   │           ├── login.html
│   │           └── register.html
│   │
│   ├── blog/            # Blog blueprint
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   ├── models.py
│   │   └── templates/
│   │       └── blog/
│   │           └── post.html
│   │
│   ├── templates/       # Shared templates
│   │   └── base.html
│   │
│   └── static/          # Static files
│       ├── css/
│       └── js/
│
├── config.py
├── requirements.txt
└── run.py
```

### Application Factory Pattern

**app/**init**.py:**

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()

def create_app(config_class='config.Config'):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    
    # Register blueprints
    from app.main import main_bp
    from app.auth import auth_bp
    from app.blog import blog_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(blog_bp, url_prefix='/blog')
    
    return app
```

---

## 🌐 Flask-RESTful (APIs)

Build REST APIs quickly with Flask-RESTful.

### Installation

```bash
pip install flask-restful
```

### Setup

```python
from flask import Flask
from flask_restful import Api, Resource

app = Flask(__name__)
api = Api(app)
```

### Creating Resources

```python
from flask_restful import Resource, reqparse, fields, marshal_with

# Define output format
user_fields = {
    'id': fields.Integer,
    'username': fields.String,
    'email': fields.String,
    'created_at': fields.DateTime(dt_format='iso8601')
}

class UserResource(Resource):
    """Single user operations."""
    
    @marshal_with(user_fields)
    def get(self, user_id):
        """GET /api/users/<id>"""
        user = User.query.get_or_404(user_id)
        return user
    
    @marshal_with(user_fields)
    def put(self, user_id):
        """PUT /api/users/<id>"""
        parser = reqparse.RequestParser()
        parser.add_argument('username', type=str)
        parser.add_argument('email', type=str)
        args = parser.parse_args()
        
        user = User.query.get_or_404(user_id)
        if args['username']:
            user.username = args['username']
        if args['email']:
            user.email = args['email']
        db.session.commit()
        
        return user
    
    def delete(self, user_id):
        """DELETE /api/users/<id>"""
        user = User.query.get_or_404(user_id)
        db.session.delete(user)
        db.session.commit()
        return '', 204


class UserListResource(Resource):
    """User collection operations."""
    
    @marshal_with(user_fields)
    def get(self):
        """GET /api/users"""
        return User.query.all()
    
    @marshal_with(user_fields)
    def post(self):
        """POST /api/users"""
        parser = reqparse.RequestParser()
        parser.add_argument('username', type=str, required=True)
        parser.add_argument('email', type=str, required=True)
        parser.add_argument('password', type=str, required=True)
        args = parser.parse_args()
        
        user = User(username=args['username'], email=args['email'])
        user.set_password(args['password'])
        db.session.add(user)
        db.session.commit()
        
        return user, 201


# Register resources
api.add_resource(UserListResource, '/api/users')
api.add_resource(UserResource, '/api/users/<int:user_id>')
```

### API Responses

| Method | Endpoint | Success Code | Description |
|--------|----------|--------------|-------------|
| GET | /api/users | 200 | List all users |
| GET | /api/users/1 | 200 | Get user 1 |
| POST | /api/users | 201 | Create user |
| PUT | /api/users/1 | 200 | Update user 1 |
| DELETE | /api/users/1 | 204 | Delete user 1 |

---

## ✅ Best Practices

### 1. Project Configuration

```python
# config.py
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-change-me'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///app.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False

class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
```

### 2. Environment Variables

Use `.env` for secrets:

```
SECRET_KEY=your-super-secret-key
DATABASE_URL=postgresql://user:pass@localhost/mydb
FLASK_ENV=development
```

Load with python-dotenv:

```python
from dotenv import load_dotenv
load_dotenv()
```

### 3. Requirements File

```bash
# Generate
pip freeze > requirements.txt

# Install
pip install -r requirements.txt
```

### 4. Error Handling

```python
@app.errorhandler(404)
def not_found(error):
    if request.path.startswith('/api/'):
        return jsonify({'error': 'Not found'}), 404
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(error):
    db.session.rollback()  # Important for database errors!
    return render_template('500.html'), 500
```

### 5. Security Checklist

- ✅ Use HTTPS in production
- ✅ Never commit secrets to git
- ✅ Hash passwords (werkzeug or bcrypt)
- ✅ Enable CSRF protection
- ✅ Validate and sanitize all input
- ✅ Set `debug=False` in production

---

## 📝 Complete Example

See the [examples/](./examples/) folder for a complete Flask application using:

- Flask-SQLAlchemy for database
- Flask-WTF for forms
- Flask-Login for authentication
- Flask-Migrate for migrations
- Blueprints for organization

---

## 🎉 Congratulations

You've completed the Flask tutorial! You now know how to:

- ✅ Write Python with OOP principles
- ✅ Build web applications with Flask
- ✅ Use databases with SQLAlchemy
- ✅ Handle forms with Flask-WTF
- ✅ Implement user authentication
- ✅ Structure large applications
- ✅ Build REST APIs

### 🚀 What's Next?

1. **Build a project** - The best way to learn!
2. **Explore more extensions** - Flask-Mail, Flask-Caching, etc.
3. **Learn deployment** - Heroku, DigitalOcean, AWS
4. **Add a frontend** - React, Vue, or HTMX

---

<p align="center">
  <a href="../03-Flask-Basics/README.md">⬅️ Previous</a> •
  <a href="../README.md">🏠 Home</a>
</p>

---

<p align="center">
  <strong>Happy Coding! 🐍🌶️</strong>
</p>
