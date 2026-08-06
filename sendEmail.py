#libs
import smtplib
import os

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from dotenv import load_dotenv

#load the env vars
load_dotenv()

def send_email(sender=os.getenv("SENDER"), whom_to="techwtom@gmail.com", username="kwota"): #Smartd066@gmail.com -alt
    #some vars
    app_password = os.getenv("APP_PASSWORD")

    subject = f"Welcome to Kwotit, {username}!"

    body = f"""
                This is a test email from kwotit!

                
                Regards,
                Kwotit Team.
            """
    
    msg = MIMEMultipart()
    msg["From"] = sender
    msg["To"] = whom_to
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender, app_password)
        server.send_message(msg)
    
    print(f"Email sent to {whom_to}")


#call func for test here
send_email()

