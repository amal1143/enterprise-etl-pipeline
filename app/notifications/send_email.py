from app.notifications.email_alert import EmailAlert

alert = EmailAlert()

alert.send(
    subject="Enterprise ETL",
    body="ETL Pipeline Completed Successfully",
    receiver="amalchenthamara1143@gmail.com"
)