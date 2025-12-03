import smtplib
import random
from email.mime.text import MIMEText


def send_otp(receiver):
    sender = "vitelahospitals@gmail.com"
    otp = str(random.randint(1000, 9999))

    msg = MIMEText("Your OTP is " + otp)
    msg["Subject"] = "Thanks for registering in Vitela Hospitals"
    msg["From"] = sender
    msg["To"] = receiver

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender, "zmjf uzrn fehc rqco")
    server.send_message(msg)
    server.quit()

    return otp




