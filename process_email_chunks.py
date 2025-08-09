#!/usr/bin/env python3
"""
Process all email chunks through Claude with the specified system prompt
"""
import os
from claude_client import ClaudeClient
from datetime import datetime

def read_system_prompt():
    """Read the system prompt from file."""
    with open('project_description/system_prompt_pt1', 'r', encoding='utf-8') as f:
        return f.read()

def process_email_chunk(chunk_path, system_prompt, claude_client, chunk_num, total_chunks):
    """Process a single email chunk file."""
    print(f"Processing {chunk_path} ({chunk_num}/{total_chunks})...")
    
    # Read the email chunk
    with open(chunk_path, 'r', encoding='utf-8') as f:
        email_content = f.read()
    
    try:
        # Send to Claude with separate system prompt
        response = claude_client.chat(
            message=email_content,
            system=system_prompt,
            model="claude-sonnet-4-20250514",
            max_tokens=15000,  # Increase for longer compressed outputs
            temperature=0.3   # Lower temperature for more consistent analysis
        )
        
        return response
    except Exception as e:
        return f"Error processing {chunk_path}: {str(e)}"

def main():
    print("Starting email chunk processing with Claude...")
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    try:
        # Initialize Claude client
        claude = ClaudeClient()
        
        # Read system prompt
        system_prompt = read_system_prompt()
        print(f"System prompt loaded: {len(system_prompt)} characters")
        
        # Find all email chunk files
        chunk_dir = "email_chunks"
        chunk_files = []
        for f in os.listdir(chunk_dir):
            if f.startswith("emails_part_") and f.endswith(".txt"):
                chunk_files.append(os.path.join(chunk_dir, f))
        
        chunk_files.sort()  # Ensure proper order
        print(f"Found {len(chunk_files)} email chunk files to process")
        
        # Create output directory
        output_dir = "compressed_outputs"
        os.makedirs(output_dir, exist_ok=True)
        
        # Process each chunk
        for i, chunk_path in enumerate(chunk_files, 1):
            # Get chunk filename for output
            chunk_filename = os.path.basename(chunk_path)
            output_filename = chunk_filename.replace("emails_part_", "compressed_").replace(".txt", "_sonnet4.txt")
            output_path = os.path.join(output_dir, output_filename)
            
            # Skip if already processed
            if os.path.exists(output_path):
                print(f"Skipping {chunk_filename} - already processed")
                continue
            
            # Process the chunk
            response = process_email_chunk(chunk_path, system_prompt, claude, i, len(chunk_files))
            
            # Save the response
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(f"# Compressed Analysis of {chunk_filename}\n")
                f.write(f"# Processed with Claude Sonnet 4\n")
                f.write(f"# Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                f.write(response)
            
            print(f"Saved compressed output to {output_path}")
            
            # Small delay to be respectful to API
            import time
            time.sleep(1)
        
        print(f"\nProcessing complete! All outputs saved in '{output_dir}' directory")
        
    except ValueError as e:
        print(f"Setup error: {e}")
        print("Make sure ANTHROPIC_API_KEY environment variable is set")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()