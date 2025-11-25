from .config import settings

def send_welcome_email(to_email: str, username: str):
    """Send welcome email"""
    subject = "Welcome to Our Platform!"
    body = f"Hello {username},\n\nThank you for registering!"
    
    # For local testing, just print
    print(f"\n{'='*50}")
    print(f"📧 EMAIL SENT")
    print(f"{'='*50}")
    print(f"To: {to_email}")
    print(f"Subject: {subject}")
    print(f"Body:\n{body}")
    print(f"{'='*50}\n")