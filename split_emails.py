#!/usr/bin/env python3
import os
import re

def split_emails_into_chunks(filename, num_chunks=10):
    """Split compressed email file into chunks without breaking emails."""
    
    # Read the compressed file
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find where the actual email content starts (after the header)
    header_end = content.find('=' * 50)
    if header_end == -1:
        print("Could not find header separator")
        return
    
    header = content[:header_end + 50]
    email_content = content[header_end + 52:]  # Skip the separator and newlines
    
    # Split into individual emails based on "Subject:" pattern
    email_pattern = r'\n(?=Subject: )'
    emails = re.split(email_pattern, email_content)
    
    # Remove empty first element if it exists
    if emails and not emails[0].strip():
        emails = emails[1:]
    
    print(f"Found {len(emails)} emails to split across {num_chunks} files")
    
    # Calculate target size per chunk
    total_size = len(email_content)
    target_size = total_size // num_chunks
    
    chunks = []
    current_chunk = []
    current_size = 0
    
    for i, email in enumerate(emails):
        email_size = len(email)
        
        # If adding this email would exceed target size and we have emails in current chunk
        if current_size + email_size > target_size and current_chunk and len(chunks) < num_chunks - 1:
            chunks.append(current_chunk)
            current_chunk = [email]
            current_size = email_size
        else:
            current_chunk.append(email)
            current_size += email_size
    
    # Add the last chunk
    if current_chunk:
        chunks.append(current_chunk)
    
    # Create the chunk files
    for i, chunk in enumerate(chunks):
        chunk_filename = f"email_chunks/emails_part_{i+1:02d}_of_{len(chunks):02d}.txt"
        
        # Create header for this chunk
        chunk_header = f"""Email Text Compression Applied:
- "From: Christopher Audretsch <audretschresearch@gmail.com>" → "From: CA"  
- Other email addresses converted to initials
- Dates shortened to YYYY-MM-DD format
- Long separator lines shortened
- Quoted text blocks (>) removed
- "On [date] [person] wrote:" blocks removed
- Duplicate consecutive lines removed
- Multiple blank lines reduced to single lines

FILE INFO:
- This is part {i+1} of {len(chunks)} files
- Contains {len(chunk)} emails
- Chunk size: ~{len(''.join(chunk)):,} characters

Original file: 587,637 words total
Compressed file: 372,431 words total
"""
        
        # Combine header with chunk content
        chunk_content = chunk_header + "\n" + "="*50 + "\n\n"
        
        # Add emails to chunk (add "Subject:" back to the beginning of each email except first)
        for j, email in enumerate(chunk):
            if j == 0:
                # First email might already start with "Subject:"
                if not email.strip().startswith('Subject:'):
                    chunk_content += "Subject: " + email
                else:
                    chunk_content += email
            else:
                chunk_content += "\n\nSubject: " + email
        
        # Write chunk file
        with open(chunk_filename, 'w', encoding='utf-8') as f:
            f.write(chunk_content)
        
        chunk_size_kb = len(chunk_content) / 1024
        print(f"Created {chunk_filename}: {len(chunk)} emails, {chunk_size_kb:.1f}KB")

def main():
    if not os.path.exists('emails_compressed.txt'):
        print("Error: emails_compressed.txt not found")
        return
    
    if not os.path.exists('email_chunks'):
        os.makedirs('email_chunks')
    
    print("Splitting compressed emails into 10 chunks...")
    split_emails_into_chunks('emails_compressed.txt')
    print("\nSplit complete! Files are in the 'email_chunks' folder.")

if __name__ == "__main__":
    main()