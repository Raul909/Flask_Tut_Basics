"""
Flask Basics - A Minimal Flask Application
Demonstrates basic routing, templates, and request handling.

Usage:
    python app.py

Then visit http://localhost:5000
"""

from flask import Flask, render_template, request, redirect, url_for, jsonify

# Create the Flask application
app = Flask(__name__)

# ============================================
# BASIC ROUTES
# ============================================

@app.route("/")
def home():
    """Home page with welcome message."""
    return render_template("index.html", title="Home")


@app.route("/about")
def about():
    """About page demonstrating simple template."""
    return render_template("about.html", title="About")


# ============================================
# URL VARIABLES
# ============================================

@app.route("/user/<username>")
def show_user(username):
    """Demonstrate URL variables."""
    return f"<h1>Profile: {username}</h1>"


@app.route("/post/<int:post_id>")
def show_post(post_id):
    """Demonstrate type converters."""
    return f"<h1>Post #{post_id}</h1>"


# ============================================
# HTTP METHODS
# ============================================

# Simple in-memory storage
messages = []


@app.route("/guestbook", methods=["GET", "POST"])
def guestbook():
    """Demonstrate GET and POST methods."""
    if request.method == "POST":
        name = request.form.get("name")
        message = request.form.get("message")
        if name and message:
            messages.append({"name": name, "message": message})
        return redirect(url_for("guestbook"))
    
    return render_template("guestbook.html", title="Guestbook", messages=messages)


# ============================================
# API ENDPOINTS
# ============================================

@app.route("/api/hello")
def api_hello():
    """Simple JSON API endpoint."""
    return jsonify({
        "message": "Hello from Flask API!",
        "status": "success"
    })


@app.route("/api/user/<username>")
def api_user(username):
    """API endpoint with URL parameter."""
    return jsonify({
        "username": username,
        "profile_url": url_for("show_user", username=username, _external=True)
    })


# ============================================
# ERROR HANDLING
# ============================================

@app.errorhandler(404)
def page_not_found(error):
    """Custom 404 error page."""
    return render_template("404.html", title="Page Not Found"), 404


# ============================================
# RUN THE APP
# ============================================

if __name__ == "__main__":
    print("=" * 50)
    print("Flask Demo App")
    print("=" * 50)
    print("\nAvailable routes:")
    print("  - http://localhost:5000/")
    print("  - http://localhost:5000/about")
    print("  - http://localhost:5000/user/yourname")
    print("  - http://localhost:5000/post/123")
    print("  - http://localhost:5000/guestbook")
    print("  - http://localhost:5000/api/hello")
    print("\n")
    
    app.run(debug=True)
