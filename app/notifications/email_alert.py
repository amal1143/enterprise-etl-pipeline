import smtplib
from email.message import EmailMessage
from app.config.settings import EMAIL_USER, EMAIL_PASSWORD


class EmailAlert:

    def send(self, subject, body, receiver):

        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = EMAIL_USER
        msg["To"] = receiver

        msg.set_content(body)

        with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
            smtp.starttls()
            smtp.login(EMAIL_USER, EMAIL_PASSWORD)
            smtp.send_message(msg)

        print("✅ Email sent successfully.")