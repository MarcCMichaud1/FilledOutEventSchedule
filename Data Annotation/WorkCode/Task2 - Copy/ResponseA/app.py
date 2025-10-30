# app.py
from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

# Create a directory to store uploaded resumes if it doesn't exist
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route('/')
def index():
    return render_template('about.html')


# Route for the about page
@app.route('/about', methods=['GET', 'POST'])
def about():
    if request.method == 'POST':
        resume = request.files['resume']
        if resume.filename != '' and resume.filename.endswith('.pdf'):
            filename = secure_filename(resume.filename)
            resume.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            return "Resume uploaded successfully!"
    return render_template('about.html')


# Route for the portfolio page


@app.route('/portfolio')
def portfolio():
    return render_template('portfolio.html')

# Route for the contact page


@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        # You can add code here to send an email or store the message in a database
        print(f"Name: {name}, Email: {email}, Message: {message}")
        return "Message sent successfully!"
    return render_template('contact.html')


if __name__ == '__main__':
    app.run(debug=True)
