#!/usr/bin/env python3
import re
from datetime import datetime

def compress_email_text(text):
    """Compress email text by removing unnecessary content."""
    
    # Split into lines for processing
    lines = text.split('\n')
    compressed_lines = []
    
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        # Skip empty lines (we'll add them back strategically)
        if not line:
            # Only add one empty line if the previous line wasn't empty
            if compressed_lines and compressed_lines[-1].strip():
                compressed_lines.append('')
            i += 1
            continue
            
        # Replace "From: Christopher Audretsch <audretschresearch@gmail.com>" with "From: CA"
        if line.startswith('From: Christopher Audretsch <audretschresearch@gmail.com>'):
            compressed_lines.append('From: CA')
        # Handle other email addresses similarly
        elif line.startswith('From: ') and '<' in line and '>' in line:
            # Extract name and make it initials
            name_part = line.split('<')[0].replace('From: ', '').strip()
            if name_part:
                initials = ''.join([word[0].upper() for word in name_part.split() if word])
                compressed_lines.append(f'From: {initials}')
            else:
                compressed_lines.append('From: ?')
        
        # Compress date format
        elif line.startswith('Date: '):
            date_str = line.replace('Date: ', '')
            try:
                # Parse various date formats and convert to YYYY-MM-DD
                # Handle formats like "Wed, 21 May 2025 11:56:49 -0700"
                if ',' in date_str:
                    date_str = date_str.split(',', 1)[1].strip()
                # Remove timezone info
                date_str = re.sub(r'\s*[-+]\d{4}$', '', date_str)
                # Parse and reformat
                parsed_date = datetime.strptime(date_str.strip(), '%d %b %Y %H:%M:%S')
                compressed_lines.append(f'Date: {parsed_date.strftime("%Y-%m-%d")}')
            except:
                # If parsing fails, just keep original but shorter
                compressed_lines.append(f'Date: {date_str[:10]}')
        
        # Replace long separator lines with shorter ones
        elif line.startswith('--') and len(line) > 10:
            compressed_lines.append('---')
        elif line.startswith('==') and len(line) > 10:
            compressed_lines.append('===')
            
        # Skip "On [date] [person] wrote:" blocks and quoted content
        elif re.match(r'^On .+ wrote:$', line):
            # Skip this line and any following quoted content (lines starting with >)
            i += 1
            while i < len(lines) and (lines[i].strip().startswith('>') or not lines[i].strip()):
                i += 1
            continue
            
        # Remove lines that start with > (quoted content)
        elif line.startswith('>'):
            i += 1
            continue
            
        # Check for duplicate content on consecutive lines
        elif compressed_lines and line == compressed_lines[-1].strip():
            # Skip duplicate line
            pass
            
        else:
            compressed_lines.append(line)
        
        i += 1
    
    return '\n'.join(compressed_lines)

def main():
    print("Compressing email text file...")
    
    # Read original file
    with open('all_emails_text.txt', 'r', encoding='utf-8') as f:
        original_text = f.read()
    
    # Add compression explanation header
    header = """Email Text Compression Applied:
- "From: Christopher Audretsch <audretschresearch@gmail.com>" → "From: CA"  
- Other email addresses converted to initials
- Dates shortened to YYYY-MM-DD format
- Long separator lines shortened
- Quoted text blocks (>) removed
- "On [date] [person] wrote:" blocks removed
- Duplicate consecutive lines removed
- Multiple blank lines reduced to single lines

Original file: {} words
""".format(len(original_text.split()))
    
    # Compress the content
    compressed_text = compress_email_text(original_text)
    
    # Combine header with compressed content
    final_text = header + "\n" + "="*50 + "\n\n" + compressed_text
    
    # Write compressed file
    with open('emails_compressed.txt', 'w', encoding='utf-8') as f:
        f.write(final_text)
    
    # Calculate compression stats
    original_words = len(original_text.split())
    compressed_words = len(compressed_text.split())
    compression_ratio = (original_words - compressed_words) / original_words * 100
    
    print(f"Compression complete!")
    print(f"Original: {original_words:,} words")
    print(f"Compressed: {compressed_words:,} words")
    print(f"Reduction: {compression_ratio:.1f}%")
    print(f"Saved to: emails_compressed.txt")

if __name__ == "__main__":
    main()