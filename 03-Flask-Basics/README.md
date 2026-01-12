# 📗 Chapter 3: Flask Basics

<p align="center">
  <img src="https://flask.palletsprojects.com/en/2.3.x/_images/flask-horizontal.png" alt="Flask Logo" width="350"/>
</p>

> **🎯 Goal:** Build your first web applications using Flask - a lightweight and powerful Python web framework.

---

## 📋 Table of Contents

- [What is Flask?](#-what-is-flask)
- [Setup & Installation](#-setup--installation)
- [Your First Flask App](#-your-first-flask-app)
- [Routing](#-routing)
- [HTTP Methods](#-http-methods)
- [Templates with Jinja2](#-templates-with-jinja2)
- [Static Files](#-static-files)
- [Request & Response](#-request--response)
- [Redirects & Errors](#-redirects--errors)
- [Project Structure](#-project-structure)

---

## 🌟 What is Flask?

Flask is a **lightweight WSGI web application framework** for Python. It's designed to make getting started quick and easy, with the ability to scale up to complex applications.

### Why Choose Flask?

| Feature | Description |
|---------|-------------|
| 🪶 **Lightweight** | Minimal core with extensions for what you need |
| 🎯 **Simple** | Easy to learn and get started |
| 🔧 **Flexible** | No enforced project structure |
| 📦 **Extensible** | Rich ecosystem of extensions |
| 📚 **Well-documented** | Excellent documentation and community |

### Flask vs Django

| Aspect | Flask | Django |
|--------|-------|--------|
| **Philosophy** | Microframework | Batteries-included |
| **Learning Curve** | Easier | Steeper |
| **Flexibility** | High | More opinionated |
| **Built-in Features** | Minimal | ORM, Admin, Auth, etc. |
| **Best For** | APIs, Microservices, Learning | Large applications |

---

## 🔧 Setup & Installation

### Step 1: Create a Virtual Environment

```bash
# Create project directory
mkdir my_flask_app
cd my_flask_app

# Create virtual environment
python -m venv venv

# Activate it
# On Linux/Mac:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

> 💡 **Why virtual environments?** They isolate project dependencies, preventing conflicts between projects.

### Step 2: Install Flask

```bash
pip install flask
```

### Step 3: Verify Installation

```bash
python -c "import flask; print(flask.__version__)"
# Output: 3.x.x
```

---

## 🚀 Your First Flask App

Create a file called `app.py`:

```python
from flask import Flask

# Create the application instance
app = Flask(__name__)

# Define a route
@app.route("/")
def hello_world():
    return "<h1>Hello, World!</h1>"

# Run the app
if __name__ == "__main__":
    app.run(debug=True)
```

### Running the App

```bash
python app.py
```

Then visit: **<http://localhost:5000>** 🎉

### What's Happening?

```mermaid
flowchart LR
    A[Browser] -->|GET /| B[Flask App]
    B -->|Route Match| C["hello_world()"]
    C -->|Return HTML| B
    B -->|Response| A
    
    style A fill:#3776AB,color:#fff
    style B fill:#000000,color:#fff
    style C fill:#4B8BBE,color:#fff
```

### Understanding the Code

```python
from flask import Flask

# __name__ tells Flask where to look for resources
app = Flask(__name__)

# @app.route() is a decorator that maps URLs to functions
@app.route("/")
def hello_world():
    return "<h1>Hello, World!</h1>"  # Response sent to browser

# debug=True enables:
# - Auto-reload on code changes
# - Detailed error pages
if __name__ == "__main__":
    app.run(debug=True)
```

> ⚠️ **Never use `debug=True` in production!** It's a security risk.

---

## 🛤️ Routing

Routing connects URLs to Python functions (called **view functions**).

### Basic Routes

```python
@app.route("/")
def home():
    return "Welcome to the Home Page!"

@app.route("/about")
def about():
    return "About Us"

@app.route("/contact")
def contact():
    return "Contact Page"
```

### URL Variables

Capture dynamic parts of the URL using `<variable_name>`:

```python
# Basic variable
@app.route("/user/<username>")
def show_user(username):
    return f"User: {username}"
# /user/john → "User: john"

# With type converter
@app.route("/post/<int:post_id>")
def show_post(post_id):
    return f"Post #{post_id}"
# /post/42 → "Post #42"
# /post/hello → 404 (not an integer!)

# Multiple variables
@app.route("/user/<username>/post/<int:post_id>")
def user_post(username, post_id):
    return f"{username}'s post #{post_id}"
```

### Type Converters

| Converter | Description | Example |
|-----------|-------------|---------|
| `string` | (default) Any text without slashes | `/user/<username>` |
| `int` | Positive integers | `/post/<int:id>` |
| `float` | Floating point values | `/price/<float:amount>` |
| `path` | Like string but includes slashes | `/file/<path:filepath>` |
| `uuid` | UUID strings | `/item/<uuid:item_id>` |

### Trailing Slashes

```python
# With trailing slash - both /about and /about/ work
@app.route("/about/")
def about():
    return "About"

# Without trailing slash - only /contact works
@app.route("/contact")
def contact():
    return "Contact"
# /contact/ returns 404!
```

> 💡 **Best Practice:** Include trailing slashes for consistency.

### URL Building with `url_for()`

Generate URLs dynamically instead of hardcoding:

```python
from flask import url_for

@app.route("/")
def index():
    # Generate URL for the 'about' function
    about_url = url_for('about')  # Returns "/about"
    return f'<a href="{about_url}">About Us</a>'

@app.route("/user/<username>")
def profile(username):
    return f"Profile: {username}"

# Generating URL with parameters
url = url_for('profile', username='john')  # Returns "/user/john"
```

---

## 📨 HTTP Methods

HTTP methods define the action to perform on a resource.

| Method | Purpose | Example |
|--------|---------|---------|
| **GET** | Retrieve data | View a page |
| **POST** | Submit data | Submit a form |
| **PUT** | Update data | Update user profile |
| **DELETE** | Delete data | Delete a post |
| **PATCH** | Partial update | Update one field |

### Handling Different Methods

```python
from flask import request

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # Handle form submission
        username = request.form["username"]
        password = request.form["password"]
        return f"Logging in {username}..."
    else:
        # Show login form
        return '''
            <form method="POST">
                <input name="username" placeholder="Username">
                <input name="password" type="password" placeholder="Password">
                <button type="submit">Login</button>
            </form>
        '''
```

### Request Lifecycle

```mermaid
sequenceDiagram
    participant Browser
    participant Flask
    participant View
    
    Browser->>Flask: HTTP Request (GET /login)
    Flask->>View: Call login()
    View->>Flask: Return HTML form
    Flask->>Browser: HTTP Response
    
    Browser->>Flask: HTTP Request (POST /login)
    Flask->>View: Call login()
    View->>View: Process form data
    View->>Flask: Return response
    Flask->>Browser: HTTP Response
```

---

## 🎨 Templates with Jinja2

Templates separate your Python logic from HTML presentation.

### Setting Up Templates

Create a `templates` folder in your project:

```
my_flask_app/
├── app.py
└── templates/
    ├── base.html
    ├── index.html
    └── user.html
```

### Basic Template Usage

**app.py:**

```python
from flask import render_template

@app.route("/hello/<name>")
def hello(name):
    return render_template("hello.html", name=name)
```

**templates/hello.html:**

```html
<!DOCTYPE html>
<html>
<head>
    <title>Hello</title>
</head>
<body>
    <h1>Hello, {{ name }}!</h1>
</body>
</html>
```

### Jinja2 Syntax

#### Variables

```html
<!-- Display a variable -->
<p>Hello, {{ username }}!</p>

<!-- Access object properties -->
<p>{{ user.email }}</p>

<!-- Access dictionary values -->
<p>{{ config['DEBUG'] }}</p>
```

#### Control Structures

```html
<!-- If/else -->
{% if user %}
    <h1>Hello, {{ user.name }}!</h1>
{% else %}
    <h1>Hello, Guest!</h1>
{% endif %}

<!-- For loops -->
<ul>
{% for item in items %}
    <li>{{ item }}</li>
{% endfor %}
</ul>

<!-- Loop with index -->
{% for item in items %}
    <li>{{ loop.index }}. {{ item }}</li>
{% endfor %}
```

#### Filters

```html
<!-- Make uppercase -->
{{ name|upper }}

<!-- Default value if None -->
{{ name|default('Anonymous') }}

<!-- Format numbers -->
{{ price|round(2) }}

<!-- Safe HTML (don't escape) -->
{{ html_content|safe }}

<!-- Truncate text -->
{{ long_text|truncate(50) }}
```

### Template Inheritance

**templates/base.html (Parent):**

```html
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}My App{% endblock %}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <nav>
        <a href="{{ url_for('index') }}">Home</a>
        <a href="{{ url_for('about') }}">About</a>
    </nav>
    
    <main>
        {% block content %}{% endblock %}
    </main>
    
    <footer>
        <p>&copy; 2024 My App</p>
    </footer>
</body>
</html>
```

**templates/index.html (Child):**

```html
{% extends "base.html" %}

{% block title %}Home - My App{% endblock %}

{% block content %}
    <h1>Welcome!</h1>
    <p>This is the home page.</p>
{% endblock %}
```

---

## 📁 Static Files

Serve CSS, JavaScript, and images from a `static` folder.

### Folder Structure

```
my_flask_app/
├── app.py
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── images/
│       └── logo.png
└── templates/
    └── index.html
```

### Linking Static Files

```html
<!-- CSS -->
<link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">

<!-- JavaScript -->
<script src="{{ url_for('static', filename='js/script.js') }}"></script>

<!-- Images -->
<img src="{{ url_for('static', filename='images/logo.png') }}" alt="Logo">
```

---

## 📥 Request & Response

### The Request Object

Access incoming request data:

```python
from flask import request

@app.route("/search")
def search():
    # Query parameters (?q=flask&page=1)
    query = request.args.get("q", "")      # Default: ""
    page = request.args.get("page", 1, type=int)
    
    return f"Searching for '{query}' on page {page}"

@app.route("/submit", methods=["POST"])
def submit():
    # Form data
    name = request.form.get("name")
    email = request.form.get("email")
    
    # JSON data
    data = request.get_json()
    
    # Headers
    user_agent = request.headers.get("User-Agent")
    
    # Cookies
    session_id = request.cookies.get("session_id")
    
    return "Submitted!"
```

### Request Properties Cheat Sheet

| Property | Description |
|----------|-------------|
| `request.args` | Query parameters (GET) |
| `request.form` | Form data (POST) |
| `request.json` | JSON data |
| `request.method` | HTTP method (GET, POST, etc.) |
| `request.headers` | HTTP headers |
| `request.cookies` | Cookies |
| `request.files` | Uploaded files |
| `request.url` | Full URL |
| `request.path` | URL path |

### Custom Responses

```python
from flask import make_response, jsonify

@app.route("/custom")
def custom_response():
    response = make_response("<h1>Custom Response</h1>")
    response.status_code = 200
    response.headers["X-Custom-Header"] = "Hello"
    return response

@app.route("/api/data")
def api_data():
    data = {"name": "Alice", "age": 25}
    return jsonify(data)  # Returns JSON with proper content-type
```

---

## 🔄 Redirects & Errors

### Redirects

```python
from flask import redirect, url_for

@app.route("/")
def index():
    return redirect(url_for("dashboard"))

@app.route("/dashboard")
def dashboard():
    return "Welcome to the Dashboard!"

# Redirect with status code
@app.route("/old-page")
def old_page():
    return redirect(url_for("new_page"), code=301)  # Permanent redirect
```

### Error Handling

```python
from flask import abort

@app.route("/user/<int:user_id>")
def get_user(user_id):
    user = find_user(user_id)  # Your function
    if user is None:
        abort(404)  # Raises 404 error
    return f"User: {user.name}"

@app.route("/admin")
def admin():
    if not is_admin():
        abort(403)  # Forbidden
    return "Admin Panel"
```

### Custom Error Pages

```python
@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template("500.html"), 500
```

**templates/404.html:**

```html
{% extends "base.html" %}

{% block content %}
    <h1>😢 Page Not Found</h1>
    <p>The page you're looking for doesn't exist.</p>
    <a href="{{ url_for('index') }}">Go Home</a>
{% endblock %}
```

---

## 📂 Project Structure

### Small Projects

```
my_app/
├── app.py              # All routes here
├── templates/
│   └── *.html
├── static/
│   ├── css/
│   ├── js/
│   └── images/
├── requirements.txt
└── .env
```

### Medium/Large Projects (Application Factory)

```
my_app/
├── app/
│   ├── __init__.py     # Application factory
│   ├── routes.py       # Routes/views
│   ├── models.py       # Database models
│   ├── forms.py        # WTForms
│   ├── templates/
│   │   ├── base.html
│   │   └── ...
│   └── static/
│       └── ...
├── config.py           # Configuration
├── run.py              # Entry point
├── requirements.txt
└── .env
```

**app/**init**.py:**

```python
from flask import Flask

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')
    
    from app import routes
    app.register_blueprint(routes.bp)
    
    return app
```

**run.py:**

```python
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run()
```

---

## 🛠️ Configuration

### Environment Variables

Create a `.env` file:

```
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
```

Load in app:

```python
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
```

### Configuration Class

**config.py:**

```python
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///app.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False
```

---

## 📝 Practice Exercises

### Exercise 1: Personal Portfolio

Create a portfolio with Home, About, Projects, and Contact pages.

<details>
<summary>💡 Hints</summary>

- Create routes for each page
- Use template inheritance
- Add a navigation bar in base template

</details>

### Exercise 2: Todo List

Build a simple todo list with add/delete functionality.

<details>
<summary>💡 Hints</summary>

- Store todos in a Python list (temporary)
- Use POST to add, GET to display
- Pass todos to template

</details>

### Exercise 3: API Endpoint

Create a REST API that returns JSON data.

<details>
<summary>💡 Hints</summary>

- Use `jsonify()` to return JSON
- Handle GET and POST methods
- Return appropriate status codes

</details>

---

## ➡️ Next Steps

You've learned Flask basics! Time to add powerful extensions! 🎉

**Continue to**: [Chapter 4: Flask Extensions](../04-Flask-Extensions/README.md)

---

<p align="center">
  <a href="../02-Python-OOP/README.md">⬅️ Previous</a> •
  <a href="../README.md">🏠 Home</a> •
  <a href="../04-Flask-Extensions/README.md">Next ➡️</a>
</p>
