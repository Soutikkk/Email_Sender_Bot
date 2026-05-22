# CLI Email Sender Bot

A simple Python Command Line Interface (CLI) application that allows you to send emails using Gmail's SMTP server. 

## Requirements

- Python 3.x installed on your system.
- No external libraries required (uses Python built-in modules `smtplib`, `email.message`, `getpass`).

## Setup Instructions

1. **Get an App Password from Gmail**
   Google no longer allows you to use your regular Google password for SMTP. You must create an App Password.
   - Go to your Google Account (Manage your Google Account).
   - Go to the **Security** tab.
   - Under "How you sign in to Google", select **2-Step Verification** (make sure it's turned on).
   - Scroll down to the bottom and click on **App passwords**.
   - Create a new App Password (e.g., name it "CLI Bot").
   - Google will provide a 16-character password. Copy it.

2. **Run the Script**
   Open your terminal (Command Prompt, PowerShell, or bash) and navigate to the folder containing this project:
   ```bash
   cd path/to/Email_Sender_Bot
   ```
   Then run the script:
   ```bash
   python sender.py
   ```

## How to Use

1. Run the script.
2. Enter your **Sender Email** (e.g., your_email@gmail.com).
3. Enter your **App Password** (the 16-character password you copied. *Note: As you type, nothing will show on the screen for security*).
4. Enter the **Receiver Email**.
5. Enter the **Subject** of the email.
6. Enter your **Message**. You can type multiple lines. When you are done, simply press `Enter` on an empty line.
7. The bot will connect to Gmail and send your email!

## Features
- **Secure Password Input**: Uses `getpass` to hide your password while typing in the CLI.
- **Clean Code**: Modular functions with comprehensive docstrings.
- **Error Handling**: Gracefully catches authentication errors, bad receiver addresses, and connection issues.
- **Multi-line Messages**: Allows drafting messages spanning multiple lines.
