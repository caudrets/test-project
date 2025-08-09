#!/usr/bin/env python3
"""
Final analysis using system_prompt_pt2a (direct from concatenated file)
"""
from claude_client import ClaudeClient
from datetime import datetime

def main():
    print("Performing final analysis using system_prompt_pt2a...")
    
    try:
        # Initialize Claude client
        claude = ClaudeClient()
        
        # Read system prompt pt2a
        with open('project_description/system_prompt_pt2a', 'r', encoding='utf-8') as f:
            system_prompt = f.read()
        
        # Read concatenated compressed file directly
        with open('concatenated_compressed.txt', 'r', encoding='utf-8') as f:
            concatenated_content = f.read()
        
        print(f"Sending to Claude for final analysis...")
        print(f"System prompt length: {len(system_prompt):,} characters")
        print(f"Concatenated content length: {len(concatenated_content):,} characters")
        
        # Send to Claude for final analysis
        response = claude.chat(
            message=concatenated_content,
            system=system_prompt,
            model="claude-sonnet-4-20250514",
            max_tokens=15000,
            temperature=0.3
        )
        
        # Save final analysis
        output_path = "final_analysis_pt2a.txt"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"# Final Meta-Analysis of Christopher Audretsch's Email Notes\n")
            f.write(f"# Processed with Claude Sonnet 4 using system_prompt_pt2a\n")
            f.write(f"# Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(response)
        
        print(f"Final analysis complete!")
        print(f"Output saved to: {output_path}")
        print(f"Final analysis length: {len(response):,} characters")
        
        # Show compression ratio from concatenated input
        original_length = len(concatenated_content)
        final_length = len(response)
        compression_ratio = (1 - final_length / original_length) * 100
        print(f"Compression ratio: {compression_ratio:.1f}% reduction from concatenated input")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()