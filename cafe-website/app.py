import os
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    """ Renders the home page of the cafe website. """
    return render_template('index.html', title='Welcome to le cafe')

@app.route('/menu')
def menu():
    """ Renders the menu page with various categories and items. """
    menu_items = {
        'Coffee': [
            {'name': 'Espresso', 'price': '€2.50'},
            {'name': 'Cappuccino', 'price': '€3.50'},
            {'name': 'Latte', 'price': '€3.80'},
            {'name': 'Americano', 'price': '€3.00'},
            {'name': 'Mocha', 'price': '€4.00'},
            {'name': 'Macchiato', 'price': '€3.20'},
        ],
        'Tea': [
            {'name': 'Earl Grey', 'price': '€3.00'},
            {'name': 'Green Tea', 'price': '€3.00'},
            {'name': 'Herbal Infusion', 'price': '€3.20'},
            {'name': 'Chai Latte', 'price': '€4.00'},
        ],
        'Pastries': [
            {'name': 'Croissant', 'price': '€2.80'},
            {'name': 'Pain au Chocolat', 'price': '€3.20'},
            {'name': 'Macarons (each)', 'price': '€2.00'},
            {'name': 'Blueberry Muffin', 'price': '€3.00'},
            {'name': 'Lemon Tart', 'price': '€4.50'},
        ],
        'Light Bites': [
            {'name': 'Quiche Lorraine', 'price': '€6.50'},
            {'name': 'Croque Monsieur', 'price': '€7.00'},
            {'name': 'Fresh Salad', 'price': '€8.00'},
        ]
    }
    return render_template('menu.html', title='Our Menu', menu_items=menu_items)

@app.route('/about')
def about():
    """ Renders the "about us" page with information about the cafe. """
    return render_template('about.html', title='About le cafe')

@app.route('/contact')
def contact():
    """ Renders the contact page with address, phone, email, and opening hours. """
    contact_info = {
        'address': '123 Rue de la Cafe, 75001 Paris, France',
        'phone': '+33 1 23 45 67 89',
        'email': 'bonjour@lecafe.com',
        'hours': [
            'Monday - Friday: 7:00 AM - 6:00 PM',
            'Saturday: 8:00 AM - 7:00 PM',
            'Sunday: 9:00 AM - 5:00 PM'
        ]
    }
    return render_template('contact.html', title='Contact Us', contact_info=contact_info)

if __name__ == '__main__':
    # Ensure the static and templates folders exist
    os.makedirs('static', exist_ok=True)
    os.makedirs('templates', exist_ok=True)

    # --- Create static/style.css if it doesn't exist ---
    css_content = """
/* General Body Styles */
body {
    font-family: 'Georgia', serif; /* A classic, elegant font */
    line-height: 1.6;
    margin: 0;
    padding: 0;
    background: #fdfaf6; /* A warm, off-white background */
    color: #333;
}

/* Header Styles */
header {
    background: #5c4033; /* Darker brown for the header */
    color: #fff;
    padding: 1em 0;
    text-align: center;
    box-shadow: 0 2px 5px rgba(0,0,0,0.2);
}

header h1 {
    margin: 0;
    font-size: 2.8em;
    font-family: 'Playfair Display', serif; /* A more decorative font for the name */
    letter-spacing: 2px;
}

/* Navigation Styles */
nav ul {
    padding: 0;
    list-style: none;
    margin-top: 10px;
}

nav ul li {
    display: inline;
    margin: 0 15px;
}

nav ul li a {
    color: #fff;
    text-decoration: none;
    font-weight: bold;
    padding: 5px 10px;
    border-radius: 5px;
    transition: background-color 0.3s ease;
}

nav ul li a:hover {
    background-color: #8b6b5a; /* Lighter brown on hover */
}

/* Main Content Styles */
main {
    padding: 20px;
    max-width: 960px;
    margin: 20px auto;
    background: #fff;
    border-radius: 8px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.1);
}

main h2 {
    color: #5c4033;
    text-align: center;
    margin-bottom: 25px;
    font-size: 2.2em;
    font-family: 'Playfair Display', serif;
}

/* Section Styling */
.section {
    margin-bottom: 30px;
    padding: 20px;
    background-color: #fdfaf6; /* Light background for sections */
    border-radius: 6px;
    border-left: 5px solid #a07d6a; /* A subtle accent border */
}

.section p {
    font-size: 1.1em;
    line-height: 1.8;
    color: #444;
}

/* Home Page Specifics */
.hero {
    text-align: center;
    padding: 50px 20px;
    background: url('https://via.placeholder.com/1200x400/8B6B5A/FFFFFF?text=Welcome+to+le+cafe') no-repeat center center/cover;
    color: #fff;
    border-radius: 8px;
    margin-bottom: 30px;
    min-height: 300px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
}

.hero h2 {
    color: #fff;
    font-size: 3.5em;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.7);
    margin-bottom: 10px;
}

.hero p {
    font-size: 1.5em;
    font-style: italic;
    text-shadow: 1px 1px 3px rgba(0,0,0,0.7);
}

/* Menu Page Specifics */
.menu-category {
    margin-bottom: 40px;
    border-bottom: 1px dashed #ccc;
    padding-bottom: 20px;
}

.menu-category:last-child {
    border-bottom: none;
    margin-bottom: 0;
    padding-bottom: 0;
}

.menu-category h3 {
    color: #a07d6a;
    font-size: 1.8em;
    border-bottom: 2px solid #a07d6a;
    padding-bottom: 10px;
    margin-bottom: 20px;
    text-align: center;
}

.menu-item {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    padding: 8px 0;
    border-bottom: 1px dotted #eee;
}

.menu-item:last-child {
    border-bottom: none;
}

.menu-item-name {
    font-weight: bold;
    font-size: 1.1em;
    color: #5c4033;
}

.menu-item-price {
    color: #777;
    font-style: italic;
    font-size: 1.1em;
}

/* Contact Page Specifics */
.contact-info p {
    margin-bottom: 10px;
    font-size: 1.1em;
    color: #444;
}

.contact-info strong {
    color: #5c4033;
}

.contact-info ul {
    list-style: none;
    padding: 0;
}

.contact-info ul li {
    margin-bottom: 5px;
    color: #444;
}

.map-placeholder {
    background-color: #eee;
    height: 300px;
    display: flex;
    justify-content: center;
    align-items: center;
    color: #888;
    border: 1px solid #ddd;
    margin-top: 30px;
    font-style: italic;
    border-radius: 6px;
}

/* Footer Styles */
footer {
    text-align: center;
    padding: 20px 0;
    background: #5c4033;
    color: #fff;
    margin-top: 30px;
    box-shadow: 0 -2px 5px rgba(0,0,0,0.2);
}

footer p {
    margin: 0;
    font-size: 0.9em;
}
"""
    base_html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title }} - le cafe</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
    <!-- Optionally link Google Fonts for better typography -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Georgia:wght@400;700&display=swap" rel="stylesheet">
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
        <p>
            At <strong>le cafe</strong>, we believe in crafting more than just coffee; we create an experience.
            Nestled in the heart of the city, our cafe is a haven where the aroma of freshly
            brewed beans mingles with the sweet scent of French pastries. We are dedicated
            to sourcing the finest ingredients, from our artisanal coffee beans to our
            locally baked goods, ensuring every visit is a delight.
        </p>
        <p>
            Come in, relax, and let us transport you to a moment of pure indulgence.
            Whether you're looking for a quick espresso, a cozy corner to read, or
            a place to gather with friends, le cafe is your perfect escape.
        </p>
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
        <p>
            Founded in 2018, <strong>le cafe</strong> was born from a passion for exquisite coffee and the desire
            to create a welcoming community space. Our founder, Léa Dubois, a trained barista
            and an avid traveler, was inspired by the intimate and vibrant cafe culture
            of Paris. She dreamt of bringing a piece of that charm and quality to our city.
        </p>
        <p>
            From a small, humble beginning, we've grown into a beloved local spot, known
            for our carefully selected beans, skilled baristas, and a warm, inviting atmosphere.
            Every cup we serve is a testament to our dedication to quality and our love
            for the craft.
        </p>
    </div>
    <div class="section">
        <h3>Our Commitment</h3>
        <p>
            We are committed to sustainability and supporting local producers whenever possible.
            Our coffee beans are ethically sourced from small farms around the world, and
            our pastries are baked fresh daily using ingredients from nearby markets.
            We believe that good food and good coffee start with good intentions and
            respect for our planet and community.
        </p>
        <p>
            Join us on our journey and become a part of the le cafe family!
        </p>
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
            <br>
            (You would embed a map here, e.g., from Google Maps, using an iframe)
        </div>
    </div>
{% endblock %}
"""

if not os.path.exists(os.path.join('static', 'style.css')):
    with open(os.path.join('static', 'style.css'), 'w', encoding='utf-8') as f:
        f.write(css_content)
if not os.path.exists(os.path.join('templates', 'base.html')):
    with open(os.path.join('templates', 'base.html'), 'w', encoding='utf-8') as f:
        f.write(base_html_content)
if not os.path.exists(os.path.join('templates', 'index.html')):
    with open(os.path.join('templates', 'index.html'), 'w', encoding='utf-8') as f:
        f.write(index_html_content)
if not os.path.exists(os.path.join('templates', 'menu.html')):
    with open(os.path.join('templates', 'menu.html'), 'w', encoding='utf-8') as f:
        f.write(menu_html_content)
if not os.path.exists(os.path.join('templates', 'about.html')):
    with open(os.path.join('templates', 'about.html'), 'w', encoding='utf-8') as f:
        f.write(about_html_content)
if not os.path.exists(os.path.join('templates', 'contact.html')):
    with open(os.path.join('templates', 'contact.html'), 'w', encoding='utf-8') as f:
        f.write(contact_html_content)

app.run(debug=True)