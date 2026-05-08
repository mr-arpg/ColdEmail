# ColdEmail

Simple Python script to send personalized cold emails from a CSV list using Gmail SMTP.

## What this project does

- Loads sender credentials from `.env`
- Reads contacts from `lista.csv`
- Sends one personalized email per contact
- Waits 3 seconds between sends to reduce spam-like behavior

## Requirements

- Python 3.10+
- A Gmail account with an app password
- Dependencies from `requirements.txt`

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Create your env file:

```bash
cp .env.example .env
```

3. Fill `.env` with:

- `SMTP_EMAIL=your_email@gmail.com`
- `SMTP_PASSWORD=your_app_password`

## Contacts file format

Create a `lista.csv` file using `;` as separator and these exact headers:

```csv
Email;First Name;Store Name
john.doe@example.com;John;Tone Lab Store
```

You can use `example_lista.csv` as a template.

## Run

```bash
python cold_script.py
```

## Notes

- `lista.csv` and `feedback/` are ignored by git.
- Keep `.env` private and never commit it.
