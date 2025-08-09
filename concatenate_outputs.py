#!/usr/bin/env python3
"""
Concatenate all compressed outputs into one file
"""
import os
from datetime import datetime

def main():
    print("Concatenating compressed outputs...")
    
    # Find all compressed output files
    output_dir = "compressed_outputs"
    output_files = []
    for f in os.listdir(output_dir):
        if f.startswith("compressed_") and f.endswith("_sonnet4.txt"):
            output_files.append(os.path.join(output_dir, f))
    
    output_files.sort()  # Ensure proper order
    print(f"Found {len(output_files)} compressed output files")
    
    # Concatenate all files
    all_content = []
    all_content.append(f"# Concatenated Compressed Email Analysis")
    all_content.append(f"# Combined from {len(output_files)} compressed outputs")
    all_content.append(f"# Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    all_content.append("")
    all_content.append("="*80)
    all_content.append("")
    
    for i, file_path in enumerate(output_files, 1):
        filename = os.path.basename(file_path)
        print(f"Adding {filename} ({i}/{len(output_files)})")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Add section header
        all_content.append(f"## SECTION {i}: {filename}")
        all_content.append("")
        all_content.append(content)
        all_content.append("")
        all_content.append("-" * 80)
        all_content.append("")
    
    # Write concatenated file
    output_path = "concatenated_compressed.txt"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(all_content))
    
    total_chars = len('\n'.join(all_content))
    total_words = len('\n'.join(all_content).split())
    
    print(f"Concatenation complete!")
    print(f"Output saved to: {output_path}")
    print(f"Total size: {total_chars:,} characters, {total_words:,} words")

if __name__ == "__main__":
    main()