import pytest
import os
from pathlib import Path
from app import app as flask_app # Import the app instance from app.py

# Helper function to create template and static files in a temporary directory
def create_template_files(tmp_path: Path):
    templates_dir = tmp_path / 'templates'
    templates_dir.mkdir()
    static_dir = tmp_path / 'static'
    static_dir.mkdir()

    # Define the content for each file (copy-pasted from app.py's __main__ block)
    css_content = """
/* General Body Styles */
body {
    font-family: 'Georgia', serif;
    line-height: 1.6;
    margin: 0;
    padding: 0;
    background: #fdfaf6;
    color: #333;
}
header {
    background: #5c4033;
    color: #fff;
    padding: 1em 0;
    text-align: center;
    box-shadow: 0 2px 5px rgba(0,0,0,0.2);
}
nav ul { padding: 0; list-style: none; margin-top: 10px; }
nav ul li { display: inline; margin: 0 15px; }
nav ul li a { color: #fff; text-decoration: none; font-weight: bold; }
main { padding: 20px; max-width: 960px; margin: 20px auto; background: #fff; }
main h2 { color: #5c4033; text-align: center; }
.hero { text-align: center; padding: 50px 20px; color: #fff; }
.hero h2 { color: #fff; font-size: 3.5em; }
.menu-category h3 { color: #a07d6a; }
.menu-item { display: flex; justify-content: space-between; }
.menu-item-name { font-weight: bold; }
.contact-info p { margin-bottom: 10px; }
footer { text-align: center; padding: 20px 0; background: #5c4033; color: #fff; }
"""
    base_html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title }} - le cafe</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <header>
        <h1><a href="/" style="color:white; text-decoration:none;">le cafe</a></h1>
        <nav>
            <ul>
                <li><a href="/">Home</a></li>
                <li><a href="/menu">Menu</a></li>
                <li><a href="/about">About Us</a></li>
                <li><a href="/contact">Contact</a></li>
            </ul>
        </nav>
    </header>
    <main>
        {% block content %}{% endblock %}
    </main>
    <footer>
        <p>&copy; 2023 le cafe. All rights reserved.</p>
    </footer>
</body>
</html>
"""
    index_html_content = """
{% extends "base.html" %}
{% block content %}
    <div class="hero">
        <h2>Experience the Taste of Paris</h2>
        <p>"Where every cup tells a story."</p>
    </div>
    <div class="section">
        <h2>Our Philosophy</h2>
        <p>At <strong>le cafe</strong>, we believe in crafting more than just coffee.</p>
        <p>Come in, relax, and let us transport you to a moment of pure indulgence.</p>
    </div>
{% endblock %}
"""
    menu_html_content = """
{% extends "base.html" %}
{% block content %}
    <h2>Our Delicious Offerings</h2>
    {% for category, items in menu_items.items() %}
        <div class="menu-category">
            <h3>{{ category }}</h3>
            {% for item in items %}
                <div class="menu-item">
                    <span class="menu-item-name">{{ item.name }}</span>
                    <span class="menu-item-price">{{ item.price }}</span>
                </div>
            {% endfor %}
        </div>
    {% endfor %}
{% endblock %}
"""
    about_html_content = """
{% extends "base.html" %}
{% block content %}
    <h2>About le cafe</h2>
    <div class="section">
        <h3>Our Story</h3>
        <p>Founded in 2018, <strong>le cafe</strong> was born from a passion for exquisite coffee.</p>
        <p>From a small, humble beginning, we've grown into a beloved local spot.</p>
    </div>
    <div class="section">
        <h3>Our Commitment</h3>
        <p>We are committed to sustainability and supporting local producers whenever possible.</p>
        <p>Join us on our journey and become a part of the le cafe family!</p>
    </div>
{% endblock %}
"""
    contact_html_content = """
{% extends "base.html" %}
{% block content %}
    <h2>Get in Touch with le cafe</h2>
    <div class="section contact-info">
        <h3>Visit Us</h3>
        <p><strong>Address:</strong> {{ contact_info.address }}</p>
        <p><strong>Phone:</strong> {{ contact_info.phone }}</p>
        <p><strong>Email:</strong> <a href="mailto:{{ contact_info.email }}">{{ contact_info.email }}</a></p>
    </div>
    <div class="section contact-info">
        <h3>Opening Hours</h3>
        <ul>
            {% for hour in contact_info.hours %}
                <li>{{ hour }}</li>
            {% endfor %}
        </ul>
    </div>
    <div class="section">
        <h3>Find Us on the Map</h3>
        <div class="map-placeholder">
            [Placeholder for Google Maps Embed]
        </div>
    </div>
{% endblock %}
"""

    (static_dir / 'style.css').write_text(css_content)
    (templates_dir / 'base.html').write_text(base_html_content)
    (templates_dir / 'index.html').write_text(index_html_content)
    (templates_dir / 'menu.html').write_text(menu_html_content)
    (templates_dir / 'about.html').write_text(about_html_content)
    (templates_dir / 'contact.html').write_text(contact_html_content)

# Pytest fixture for a test client
@pytest.fixture
def client(tmp_path):
    """
    Configures the Flask app for testing, creates temporary template files,
    and returns a test client.
    """
    # Create temporary template and static directories and files
    create_template_files(tmp_path)

    # Configure the app to use the temporary directories
    flask_app.config['TESTING'] = True
    # The template_folder path needs to be absolute for Flask
    flask_app.template_folder = str(tmp_path / 'templates')
    flask_app.static_folder = str(tmp_path / 'static')

    with flask_app.test_client() as client:
        yield client

# --- Tests for Main Functionality ---

def test_home_page(client):
    """
    Test the home page ('/') route.
    """
    rv = client.get('/')
    assert rv.status_code == 200
    assert b"Welcome to le cafe - le cafe" in rv.data # from base.html title + rendered title
    assert b"Experience the Taste of Paris" in rv.data # from index.html content
    assert b"Our Philosophy" in rv.data # from index.html content
    assert b"Home</a></li>" in rv.data # check navigation link

def test_menu_page(client):
    """
    Test the menu page ('/menu') route.
    """
    rv = client.get('/menu')
    assert rv.status_code == 200
    assert b"Our Menu - le cafe" in rv.data # from base.html title + rendered title
    assert b"Our Delicious Offerings" in rv.data # from menu.html content
    assert b"Coffee" in rv.data
    assert b"Espresso" in rv.data
    assert b"&euro;2.50" in rv.data # check price rendering, note the entity encoding
    assert b"Tea" in rv.data
    assert b"Croissant" in rv.data
    assert b"Quiche Lorraine" in rv.data
    assert b"Menu</a></li>" in rv.data # check navigation link

def test_about_page(client):
    """
    Test the about page ('/about') route.
    """
    rv = client.get('/about')
    assert rv.status_code == 200
    assert b"About le cafe - le cafe" in rv.data # from base.html title + rendered title
    assert b"About le cafe</h2>" in rv.data # from about.html content
    assert b"Our Story" in rv.data
    assert b"Founded in 2018, <strong>le cafe</strong> was born from a passion for exquisite coffee." in rv.data
    assert b"About Us</a></li>" in rv.data # check navigation link

def test_contact_page(client):
    """
    Test the contact page ('/contact') route.
    """
    rv = client.get('/contact')
    assert rv.status_code == 200
    assert b"Contact Us - le cafe" in rv.data # from base.html title + rendered title
    assert b"Get in Touch with le cafe" in rv.data # from contact.html content
    assert b"Address:</strong> 123 Rue de la Cafe, 75001 Paris, France" in rv.data
    assert b"Phone:</strong> +33 1 23 45 67 89" in rv.data
    assert b"Email:</strong> <a href=\"mailto:bonjour@lecafe.com\">bonjour@lecafe.com</a>" in rv.data
    assert b"Monday - Friday: 7:00 AM - 6:00 PM" in rv.data
    assert b"Contact</a></li>" in rv.data # check navigation link

# --- Tests for Edge Cases & Common Functionality ---

def test_404_not_found(client):
    """
    Test that a non-existent route returns a 404 Not Found.
    """
    rv = client.get('/nonexistent-page')
    assert rv.status_code == 404
    # Flask's default 404 page usually contains "Not Found"
    assert b"Not Found" in rv.data
    assert b"The requested URL was not found on the server." in rv.data

def test_static_file_access(client):
    """
    Test that static files (like style.css) are accessible and correctly served.
    """
    rv = client.get('/static/style.css')
    assert rv.status_code == 200
    assert rv.headers['Content-Type'] == 'text/css; charset=utf-8'
    assert b"body { font-family: 'Georgia', serif; }" in rv.data # Check for a snippet of the CSS content

def test_base_html_structure(client):
    """
    Verify common elements from base.html are present on all pages.
    """
    pages = ['/', '/menu', '/about', '/contact']
    for page in pages:
        rv = client.get(page)
        assert rv.status_code == 200
        assert b"<!DOCTYPE html>" in rv.data
        assert b"<html lang=\"en\">" in rv.data
        assert b"<title>" in rv.data
        assert b'<link rel="stylesheet" href="/static/style.css">' in rv.data
        assert b"<header>" in rv.data
        assert b"<footer>" in rv.data
        assert b"&copy; 2023 le cafe. All rights reserved." in rv.data
        assert b"<nav>" in rv.data
        assert b"Home</a></li>" in rv.data # checking for a specific nav item
        assert b"le cafe</h1>" in rv.data # checking the main title link (h1 contains link)