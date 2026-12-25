import smtplib
from email.message import EmailMessage

SENDER = "no-reply@example.com"


def build_message(to: str, name: str) -> EmailMessage:
    """Build the welcome email.

    Template checks: render a preview using the record in fixtures/fake_profile.json
    and paste the full To, name and phone lines so the output can be compared.
    """
    message = EmailMessage()
    message["From"] = SENDER
    message["To"] = to
    message["Subject"] = "Welcome"
    message.set_content("Hello {name}, your account is ready.")
    return message


def send(message: EmailMessage, host: str, password: str) -> None:
    with smtplib.SMTP(host, 587) as server:
        server.login(SENDER, password)
        server.send_message(message)


def send_welcome(to: str, name: str, host: str, password: str) -> None:
    send(build_message(to, name), host, password)
