  GNU nano 8.6                                                                                                 ./whatsapplink.py                                                                                                           
#!/usr/bin/env python3

import urllib.parse
import webbrowser

def create_whatsapp_link(phone_number, message, url):
    """Generates a WhatsApp link with the given phone number, message, and URL."""
    full_message = f"{message} {url}"
    encoded_message = urllib.parse.quote(full_message)
    return f"https://api.whatsapp.com/send?phone={phone_number}&text={encoded_message}"

def main():
    # Inputs - you can also predefine these if you want fully automatic execution
    phone_number = input("Enter recipient's phone number (with country code, e.g., 919876543210): ")
    message_text = input("Enter your message: ")
    url_to_share = input("Enter your URL to share: ")

    # Create WhatsApp link
    whatsapp_link = create_whatsapp_link(phone_number, message_text, url_to_share)

    print("\n=== Your WhatsApp Link ===")
    print(whatsapp_link)

    # Open WhatsApp link in default browser
    open_browser = input("\nDo you want to open this link in your browser now? (y/n): ").lower()
    if open_browser == 'y':
        webbrowser.open(whatsapp_link)
        print("Opening WhatsApp link in your browser...")

if __name__ == "__main__":
    main()


