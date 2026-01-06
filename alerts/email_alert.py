import smtplib
from email.mime.text import MIMEText

class EmailAlert:
    def __init__(self, sender, app_password, recipient):
        self.sender = sender
        self.app_password = app_password
        self.recipient = recipient

    def send(self, subject, body):
        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = self.sender
        msg["To"] = self.recipient

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(self.sender, self.app_password)
            server.sendmail(self.sender, [self.recipient], msg.as_string())
