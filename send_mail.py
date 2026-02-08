import smtplib
import time
import random
import os
from email.message import EmailMessage
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = os.getenv("EMAIL_USER")
APP_PASSWORD = os.getenv("EMAIL_PASS")

if not SENDER_EMAIL or not APP_PASSWORD:
    raise ValueError("EMAIL_USER or EMAIL_PASS not found in .env")

SUBJECT = "Your Subject Here"  # Replace with your actual subject

BODY = """
// Write your email body here
"""

RESUME_PATH = "resume.pdf"
if not os.path.exists(RESUME_PATH):
    raise FileNotFoundError(f"Resume not found at {RESUME_PATH}")
EMAIL_LIST_FILE = "emails.txt"
if not os.path.exists(EMAIL_LIST_FILE):
    raise FileNotFoundError(f"Email list file not found at {EMAIL_LIST_FILE}")


def load_emails(file_path):
    with open(file_path, "r") as f:
        return [line.strip() for line in f if line.strip()]

def send_emails():
    emails = load_emails(EMAIL_LIST_FILE)

    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls()
    server.login(SENDER_EMAIL, APP_PASSWORD)

    for receiver in emails:
        msg = EmailMessage()
        msg["From"] = SENDER_EMAIL
        msg["To"] = receiver
        msg["Subject"] = SUBJECT
        msg.set_content(BODY)

        CANDIDATE_NAME = "Your Name"  # Replace with your actual name
        resume_filename = CANDIDATE_NAME.replace(" ", "_") + "_Resume.pdf"

        with open(RESUME_PATH, "rb") as f:
            file_data = f.read()

        msg.add_attachment(
            file_data,
            maintype="application",
            subtype="pdf",
            filename=resume_filename
        )

        server.send_message(msg)
        print(f"✅ Sent to {receiver}")

        delay = random.randint(5, 10)
        print(f"⏳ Waiting {delay} seconds...")
        time.sleep(delay)

    server.quit()
    print("All emails sent successfully.")

if __name__ == "__main__":
    send_emails()
