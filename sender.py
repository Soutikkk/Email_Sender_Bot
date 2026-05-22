import smtplib
from email.message import EmailMessage
import getpass
import sys

def get_email_details():
    """
    Prompts the user to enter email details.
    Returns a dictionary containing the sender, password, receiver, subject, and message.
    """
    print("=== Python CLI Email Sender ===")
    print("Note: You MUST use an App Password, not your regular Gmail password.")
    
    sender_email = input("Sender Email: ").strip()
    
    # Use getpass to hide password input from the terminal
    app_password = getpass.getpass("App Password (input will be hidden): ").strip()
    
    receiver_email = input("Receiver Email: ").strip()
    subject = input("Subject: ").strip()
    
    print("Message (Enter your message below. Press Enter on an empty line to finish):")
    message_lines = []
    while True:
        line = input()
        if line == "":
            break
        message_lines.append(line)
        
    message = "\n".join(message_lines)
    
    return {
        "sender": sender_email,
        "password": app_password,
        "receiver": receiver_email,
        "subject": subject,
        "message": message
    }

def send_email(details):
    """
    Sends an email using Gmail's SMTP server.
    """
    # Create the email message object
    msg = EmailMessage()
    msg['Subject'] = details['subject']
    msg['From'] = details['sender']
    msg['To'] = details['receiver']
    msg.set_content(details['message'])

    try:
        print("\nConnecting to Gmail SMTP server...")
        # Connect to Gmail's SMTP server using SSL on port 465
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            # Login with sender email and app password
            smtp.login(details['sender'], details['password'])
            
            print("Sending email...")
            # Send the created email message
            smtp.send_message(msg)
            
            print("✅ Email sent successfully!")
            return True
            
    except smtplib.SMTPAuthenticationError:
        print("❌ Error: Authentication failed.")
        print("Please ensure you are using a valid Gmail App Password and not your regular password.")
        print("Also check if you entered the correct sender email.")
    except smtplib.SMTPRecipientsRefused:
        print("❌ Error: Recipient address refused. Please check the receiver email.")
    except smtplib.SMTPConnectError:
        print("❌ Error: Failed to connect to the SMTP server. Check your internet connection.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")
    
    return False

def main():
    try:
        details = get_email_details()
        
        # Basic validation to ensure required fields are present
        if not all([details['sender'], details['password'], details['receiver']]):
            print("\n❌ Error: Sender, password, and receiver are required fields.")
            sys.exit(1)
            
        send_email(details)
        
    except KeyboardInterrupt:
        # Handle the case where the user presses Ctrl+C
        print("\n\nOperation cancelled by user. Exiting...")
        sys.exit(0)

if __name__ == "__main__":
    main()
