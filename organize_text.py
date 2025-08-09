#!/usr/bin/env python3
"""
Organize the concatenated compressed text
"""
from claude_client import ClaudeClient
from datetime import datetime

def main():
    print("Organizing concatenated compressed text...")
    
    # System prompt for organization
    system_prompt = """# Background
The user (Christopher Audretsch) has been analyzing his personal email notes using Claude. The emails are essentially his notes to himself covering AI research, philosophy, memetics, and personal optimization. 

The text you're about to receive is the concatenated output from 10 separate Claude analyses of email chunks. Each analysis followed a structured format with sections like [THEMES], [KEY_CONCEPTS], [GAPS], and [COMPRESSED_CONTENT].

# Task: Text Organization
Your job is to ORGANIZE this text, not summarize it. This is a reorganization step to clean up formatting and remove redundancy before final analysis.

## What to REMOVE:
- Structural markers like "[THEMES]", "[KEY_CONCEPTS]", "[GAPS]", "[COMPRESSED_CONTENT]"
- Metadata like "This response will be approximately X words..."
- Section headers like "## SECTION 1:" and divider lines
- File processing timestamps and technical metadata
- Repetitive content that appears multiple times across sections
- Duplicate information that's essentially the same across different analyses

## What to PRESERVE:
- ALL substantive content about ideas, insights, research directions, philosophical positions
- Unique observations and analysis from each section
- Specific examples, quotes, and concrete details
- Cross-references and connections between concepts
- Temporal information when it adds context

## Organization Approach:
- Group related concepts together logically
- Maintain narrative flow while removing structural artifacts
- Preserve the comprehensive nature of the content
- Create smooth transitions between topics
- Eliminate redundancy without losing nuance

The output should read as a coherent, organized analysis rather than 10 separate structured reports. Keep all the intellectual substance while making it more readable and less repetitive."""

    try:
        # Initialize Claude client
        claude = ClaudeClient()
        
        # Read concatenated file
        with open('concatenated_compressed.txt', 'r', encoding='utf-8') as f:
            concatenated_content = f.read()
        
        print(f"Sending to Claude for organization...")
        print(f"Content length: {len(concatenated_content):,} characters")
        
        # Send to Claude for organization
        response = claude.chat(
            message=concatenated_content,
            system=system_prompt,
            model="claude-sonnet-4-20250514",
            max_tokens=15000,
            temperature=0.1  # Lower temperature for consistent organization
        )
        
        # Save organized text
        output_path = "organized_compressed.txt"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"# Organized Compressed Email Analysis\n")
            f.write(f"# Organized by Claude Sonnet 4\n") 
            f.write(f"# Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(response)
        
        print(f"Organization complete!")
        print(f"Output saved to: {output_path}")
        print(f"Organized length: {len(response):,} characters")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()