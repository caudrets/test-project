#!/usr/bin/env python3
"""
Claude API client setup
"""
import os
from anthropic import Anthropic

class ClaudeClient:
    def __init__(self, api_key=None):
        """Initialize Claude client with API key from environment or parameter."""
        if api_key is None:
            api_key = os.getenv('ANTHROPIC_API_KEY')
        
        if not api_key:
            raise ValueError("API key required. Set ANTHROPIC_API_KEY environment variable or pass api_key parameter.")
        
        self.client = Anthropic(api_key=api_key)
    
    def chat(self, message, system=None, model="claude-sonnet-4-20250514", max_tokens=4000, temperature=0.7):
        """Send a message to Claude and get response."""
        try:
            kwargs = {
                "model": model,
                "max_tokens": max_tokens,
                "temperature": temperature,
                "messages": [{"role": "user", "content": message}]
            }
            
            if system:
                kwargs["system"] = system
            
            response = self.client.messages.create(**kwargs)
            return response.content[0].text
        except Exception as e:
            return f"Error: {str(e)}"
    
    def analyze_file(self, file_path, prompt="Analyze this text:", model="claude-sonnet-4-20250514"):
        """Analyze a text file with Claude."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            full_prompt = f"{prompt}\n\n{content}"
            return self.chat(full_prompt, model=model)
        except FileNotFoundError:
            return f"Error: File not found: {file_path}"
        except Exception as e:
            return f"Error reading file: {str(e)}"

if __name__ == "__main__":
    # Example usage
    try:
        claude = ClaudeClient()
        response = claude.chat("Hello, Claude! How are you today?")
        print(response)
    except ValueError as e:
        print(f"Setup required: {e}")
        print("\nTo use this script:")
        print("1. Get your API key from https://console.anthropic.com/")
        print("2. Set environment variable: export ANTHROPIC_API_KEY='your-key-here'")
        print("3. Or pass it directly: ClaudeClient(api_key='your-key')")