# app.py
from flask import Flask, render_template, request, flash, redirect, url_for
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import os
import pyotp  # for 2FA


app = Flask(__name__)
# app.secret_key = 'your_secret_key_here'  # needed for flash messages


# Email settings (update with your details)
EMAIL_ADDRESS = 'your_email@example.com'
EMAIL_PASSWORD = 'your_email_password'
SMTP_SERVER = 'smtp.example.com'
SMTP_PORT = 587


# 2FA setup (example with pyotp)
# totp = pyotp.TOTP('your_2fa_secret_key').now()

'''
def send_email(name, email, message):
    try:
        msg = MIMEMultipart()
        msg['From'] = EMAIL_ADDRESS
        msg['To'] = EMAIL_ADDRESS
        msg['Subject'] = 'Contact Form Message'
        body = f"Name: {name}\nEmail: {email}\nMessage: {message}"
        msg.attach(MIMEText(body, 'plain'))

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        # For 2FA, you might need app-specific password or handle OTP differently
        # server.login(EMAIL_ADDRESS, EMAIL_PASSWORD + totp)  # example, adjust as needed
        text = msg.as_string()
        server.sendmail(EMAIL_ADDRESS, EMAIL_ADDRESS, text)
        server.quit()
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False
'''

# Route for the home page


@app.route('/')
def index():
    return render_template('about.html')


# Route for the about page
@app.route('/about')
def about():
    pdf_path = 'static/resume.pdf'  # embed a specific PDF
    return render_template('about.html', pdf_path=pdf_path)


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
        # if send_email(name, email, message):
        #    flash('Message sent successfully!', 'success')
        # else:
        #    flash('Failed to send message. Please try again.', 'error')
        return redirect(url_for('contact'))
    return render_template('contact.html')


if __name__ == '__main__':
    app.run(debug=True)
