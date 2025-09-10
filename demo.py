#!/usr/bin/env python3
"""
Simple demo script for the Spotify Agent
========================================

This script demonstrates how to use the Spotify Agent programmatically.
Perfect for testing and showing the AI class how function calling works.
"""

from spotify_agent import SpotifyAgent

def demo_function_calling():
    """Demonstrate the Spotify Agent's function calling capabilities."""
    print("🎵 Spotify Agent Function Calling Demo")
    print("=" * 50)
    
    try:
        # Initialize the agent
        agent = SpotifyAgent()
        
        # Test cases to demonstrate function calling
        test_prompts = [
            "Play Bohemian Rhapsody by Queen",
            "Play some jazz music",
            "Play Imagine by John Lennon",
            "Play the latest Taylor Swift song"
        ]
        
        for prompt in test_prompts:
            print(f"\n📝 User Input: '{prompt}'")
            print("🤖 Agent Response:")
            response = agent.chat_with_agent(prompt)
            print(f"   {response}")
            print("-" * 30)
            
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        print("Make sure you have:")
        print("1. Created a .env file with your API keys")
        print("2. Installed required packages: pip install -r requirements.txt")
        print("3. Spotify is open and playing on a device")

if __name__ == "__main__":
    demo_function_calling()
