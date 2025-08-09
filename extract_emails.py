#!/usr/bin/env python3
import mailbox
import html
import re
from email.utils import parsedate_to_datetime

def extract_text_from_email(msg):
    """Extract text content from an email message."""
    text_content = []
    
    # Get basic info
    subject = msg.get('Subject', 'No Subject')
    date = msg.get('Date', 'No Date')
    sender = msg.get('From', 'Unknown Sender')
    
    text_content.append(f"Subject: {subject}")
    text_content.append(f"From: {sender}")
    text_content.append(f"Date: {date}")
    text_content.append("-" * 50)
    
    # Extract body text
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                body = part.get_payload(decode=True)
                if body:
                    text_content.append(body.decode('utf-8', errors='ignore'))
            elif part.get_content_type() == "text/html":
                # Fallback to HTML if no plain text
                body = part.get_payload(decode=True)
                if body:
                    html_text = body.decode('utf-8', errors='ignore')
                    # Simple HTML tag removal
                    clean_text = re.sub('<[^<]+?>', '', html_text)
                    clean_text = html.unescape(clean_text)
                    text_content.append(clean_text)
    else:
        # Single part message
        body = msg.get_payload(decode=True)
        if body:
            text_content.append(body.decode('utf-8', errors='ignore'))
    
    return '\n'.join(text_content) + '\n\n'

def main():
    print("Processing Gmail mbox file...")
    
    # Open the mbox file
    mbox = mailbox.mbox('All mail Including Spam and Trash.mbox')
    
    all_emails_text = []
    email_count = 0
    
    for message in mbox:
        email_text = extract_text_from_email(message)
        all_emails_text.append(email_text)
        email_count += 1
        
        if email_count % 50 == 0:
            print(f"Processed {email_count} emails...")
    
    # Write all text to a single file
    with open('all_emails_text.txt', 'w', encoding='utf-8') as f:
        f.write(f"Gmail Export - All Email Text\n")
        f.write(f"Total emails processed: {email_count}\n")
        f.write(f"=" * 60 + "\n\n")
        
        for email_text in all_emails_text:
            f.write(email_text)
    
    print(f"Complete! Processed {email_count} emails.")
    print("All email text saved to: all_emails_text.txt")

if __name__ == "__main__":
    main()