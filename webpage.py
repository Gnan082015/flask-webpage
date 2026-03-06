
from flask import Flask

# Create Flask app
app = Flask(__name__)

# Home Route
@app.route('/')
def home():
    return "Welcome to My Flask Web Application!"

# About Route
@app.route('/about')
def about():
    return "This is the About Page."

# Contact Route
@app.route('/contact')
def contact():
    return "Contact us at: example@email.com"

# Dynamic Route
@app.route('/user/<name>')
def user(name):
    return f"Hello {name}, Welcome to Flask!"

# Run the application
if __name__ == '__main__':
    app.run(debug=True)