#!/usr/bin/env python3
"""
Process just the first email chunk with Claude Sonnet 4
"""
import os
from claude_client import ClaudeClient
from datetime import datetime

def main():
    print("Processing first email chunk with Claude Sonnet 4...")

    try:
        # Initialize Claude client
        claude = ClaudeClient()

        # Read system prompt
        with open('project_description/system_prompt_pt1', 'r', encoding='utf-8') as f:
            system_prompt = f.read()

        # Read first email chunk
        chunk_path = "email_chunks/emails_part_01_of_10.txt"
        with open(chunk_path, 'r', encoding='utf-8') as f:
            email_content = f.read()

        print(f"Sending to Claude Sonnet 4...")
        print(f"System prompt length: {len(system_prompt):,} characters")
        print(f"Email content length: {len(email_content):,} characters")

        # Send to Claude with separate system prompt
        response = claude.chat(
            message=email_content,
            system=system_prompt,
            model="claude-sonnet-4-20250514",
            max_tokens=15000,
            temperature=0.3
        )

        # Create output directory
        os.makedirs("compressed_outputs", exist_ok=True)

        # Save the response
        output_path = "compressed_outputs/compressed_01_of_10_sonnet4.txt"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"# Compressed Analysis of emails_part_01_of_10.txt\n")
            f.write(f"# Processed with Claude Sonnet 4\n")
            f.write(f"# Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(response)

        print(f"Processing complete! Output saved to: {output_path}")
        print(f"Output length: {len(response):,} characters")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
