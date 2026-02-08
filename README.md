# AUTOMAIL SENDER - A Cold Email Automation Script

This project automates sending **cold emails** with the **same subject, same body, and same resume** to **multiple recipients**, while following **safe email-sending practices** to avoid spam detection.

The script:

- Sends emails **one by one**
- Adds a **5–10 second random delay** between emails
- Keeps **email credentials secure** using a `.env` file
- Attaches a resume with a **custom filename** (your name)

---

## 🚀 Features

- ✅ Send the same email to multiple recipients
- ✅ Secure credential handling (`.env` file)
- ✅ Random delay (5–10 seconds) between emails
- ✅ Custom resume filename (e.g., `Amarnath_Kumar_Resume.pdf`)
- ✅ Gmail SMTP support
- ✅ Easy to extend and customize

---

## 📁 Project Structure

```
cold-mailer/
│── send_mail.py
│── resume.pdf
│── emails.txt          # Not committed to git
│── .env                # Not committed to git
│── .gitignore
│── README.md
```

---

## 🛠 Requirements

- Python 3.8+
- Gmail account with **App Password enabled**

### Install dependencies

```bash
pip install python-dotenv
```

---

## 🔐 Setup (Important)

### 1️⃣ Create `.env` file

Create a file named `.env` in the project root:

```env
EMAIL_USER=yourmail@gmail.com
EMAIL_PASS=your_gmail_app_password
```

⚠️ **Do NOT commit this file to GitHub**

Add this to `.gitignore`:

```
.env
emails.txt
```

---

### 2️⃣ Create `emails.txt`

Add one recipient email per line:

```txt
hr@company1.com
careers@company2.in
jobs@startupxyz.com
recruitment@company4.com
```

---

### 3️⃣ Resume file

Place your resume in the project folder:

```
resume.pdf
```

The recruiter will receive it as:

```
Your_Name_Resume.pdf
```

---

## ▶️ How to Run

```bash
python send_mail.py
```

### Sample Output

```
✅ Sent to hr@company1.com
⏳ Waiting 7 seconds...
✅ Sent to careers@company2.in
⏳ Waiting 5 seconds...
🎯 All emails sent successfully.
```

---

## 📌 Best Practices (Recommended)

| Rule              | Reason             |
| ----------------- | ------------------ |
| 5–10 sec delay    | Avoid spam filters |
| No CC/BCC         | Looks suspicious   |
| ≤ 40 emails/day   | Gmail safety limit |
| App Password only | Secure login       |

---

## 🔧 Customization

### Change email subject

```python
SUBJECT = "Application for Software Engineer Role"
```

### Change email body

### Change resume filename format

```python
CANDIDATE_NAME = "Amarnath Kumar"
resume_filename = CANDIDATE_NAME.replace(" ", "_") + "_Resume.pdf"
```

---

## ⚠️ Disclaimer

This script is intended for **ethical and professional use only**.  
Do **not** use it for spam or unsolicited bulk emailing.

---

## 📈 Possible Enhancements

- CSV support (email + company name)
- Personalized email body per company
- Outlook / Yahoo SMTP support
- Logging failed emails
- Retry mechanism

---

## 👤 Author

**Amarnath Kumar**

---

## ⭐ If this helped you

Give the repository a ⭐ and feel free to extend it!
