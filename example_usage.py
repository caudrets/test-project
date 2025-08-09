#!/usr/bin/env python3
"""
Example usage of Claude API for analyzing your email chunks
"""
from claude_client import ClaudeClient
import os

def analyze_email_chunk(chunk_filename, claude_client):
    """Analyze a specific email chunk file."""
    print(f"\nAnalyzing {chunk_filename}...")
    
    prompt = """Please analyze this collection of emails and provide:
1. Main themes and topics discussed
2. Key insights or interesting patterns
3. Most important or noteworthy emails
4. Summary of the content

Keep your analysis concise but thorough."""
    
    result = claude_client.analyze_file(chunk_filename, prompt)
    return result

def main():
    try:
        # Initialize Claude client
        claude = ClaudeClient()
        
        # Example 1: Simple chat
        print("=== Simple Chat Example ===")
        response = claude.chat("What are the key benefits of using Python for data analysis?")
        print(response[:200] + "..." if len(response) > 200 else response)
        
        # Example 2: Analyze first email chunk
        print("\n=== Email Analysis Example ===")
        chunk_file = "email_chunks/emails_part_01_of_10.txt"
        if os.path.exists(chunk_file):
            analysis = analyze_email_chunk(chunk_file, claude)
            print(analysis[:500] + "..." if len(analysis) > 500 else analysis)
        else:
            print(f"Email chunk file not found: {chunk_file}")
        
        # Example 3: Different model
        print("\n=== Different Model Example ===")
        response = claude.chat(
            "Explain machine learning in one sentence.", 
            model="claude-3-haiku-20240307",  # Faster, cheaper model
            max_tokens=100
        )
        print(response)
        
    except ValueError as e:
        print(f"Setup required: {e}")
        print("\nTo use this script:")
        print("1. Get your API key from https://console.anthropic.com/")
        print("2. Set environment variable: export ANTHROPIC_API_KEY='your-key-here'")
        print("   On Windows: set ANTHROPIC_API_KEY=your-key-here")

if __name__ == "__main__":
    main()