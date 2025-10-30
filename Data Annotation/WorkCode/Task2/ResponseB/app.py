from flask import Flask, render_template, request, redirect, url_for, flash
import os
import smtplib
from email.message import EmailMessage


app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for flash messages


@app.route('/')
def index():
    return redirect(url_for('about'))


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/portfolio')
def portfolio():
    return render_template('portfolio.html')


@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()

        if not name or not email or not message:
            flash("All fields are required.", "error")
            return redirect(url_for('contact'))

        # Build email message
        try:
            msg = EmailMessage()
            msg['Subject'] = f'New Contact Form Submission from {name}'
            msg['From'] = email
            # Replace with your actual email
            msg['To'] = 'your_email@example.com'
            msg.set_content(
                f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}")

            # NOTE: This assumes you use 2FA (e.g., Gmail with App Password)
            # You must generate an app-specific password if using Gmail
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login('your_email@example.com', 'your_app_password')
                smtp.send_message(msg)

            flash("Your message has been sent successfully!", "success")
        except Exception as e:
            print("Email sending failed:", e)
            flash(
                "An error occurred while sending your message. Please try again later.", "error")

        return redirect(url_for('contact'))

    return render_template('contact.html')


if __name__ == '__main__':
    app.run(debug=True)
