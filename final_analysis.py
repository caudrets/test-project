#!/usr/bin/env python3
"""
Final analysis and compression using system_prompt_pt2
"""
from claude_client import ClaudeClient
from datetime import datetime

def main():
    print("Performing final analysis and compression...")
    
    try:
        # Initialize Claude client
        claude = ClaudeClient()
        
        # Read system prompt pt2
        with open('project_description/system_prompt_pt2', 'r', encoding='utf-8') as f:
            system_prompt = f.read()
        
        # Read organized text
        with open('organized_compressed.txt', 'r', encoding='utf-8') as f:
            organized_content = f.read()
        
        print(f"Sending to Claude for final analysis...")
        print(f"System prompt length: {len(system_prompt):,} characters")
        print(f"Organized content length: {len(organized_content):,} characters")
        
        # Send to Claude for final analysis
        response = claude.chat(
            message=organized_content,
            system=system_prompt,
            model="claude-sonnet-4-20250514",
            max_tokens=15000,
            temperature=0.2  # Slightly higher for more synthetic thinking
        )
        
        # Save final analysis
        output_path = "final_analysis.txt"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"# Final Analysis of Christopher Audretsch's Email Notes\n")
            f.write(f"# Processed with Claude Sonnet 4 using system_prompt_pt2\n")
            f.write(f"# Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(response)
        
        print(f"Final analysis complete!")
        print(f"Output saved to: {output_path}")
        print(f"Final analysis length: {len(response):,} characters")
        
        # Show compression ratio
        original_length = len(organized_content)
        final_length = len(response)
        compression_ratio = (1 - final_length / original_length) * 100
        print(f"Compression ratio: {compression_ratio:.1f}% reduction")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()