#!/usr/bin/env python3
"""
Spotify AI Agent Demo
=====================

A simple AI Agent that can play songs on Spotify using OpenAI's function calling.
This is designed for an AI class demo showing how to integrate external APIs with AI agents.

Author: AI Assistant
Date: 2025
"""

import os
import json
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from openai import OpenAI
from dotenv import load_dotenv
from typing import Dict, Any

# Load environment variables
load_dotenv()

class SpotifyAgent:
    """
    An AI Agent that can control Spotify playback using OpenAI's function calling.
    """
    
    def __init__(self):
        """Initialize the Spotify Agent with OpenAI client and Spotify API."""
        # Initialize OpenAI client
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        
        # Initialize Spotify client
        self.spotify = self._setup_spotify_client()
        
        # Define the function schema for OpenAI
        self.functions = [
            {
                "name": "play_song",
                "description": "Play a song on Spotify by searching for the song name",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "song_name": {
                            "type": "string",
                            "description": "The name of the song to play (e.g., 'Bohemian Rhapsody', 'Imagine by John Lennon')"
                        }
                    },
                    "required": ["song_name"]
                }
            }
        ]
    
    def _setup_spotify_client(self) -> spotipy.Spotify:
        """Set up and authenticate with Spotify API."""
        try:
            # Spotify OAuth setup
            scope = "user-modify-playback-state user-read-playback-state"
            
            sp_oauth = SpotifyOAuth(
                client_id=os.getenv('SPOTIFY_CLIENT_ID'),
                client_secret=os.getenv('SPOTIFY_CLIENT_SECRET'),
                redirect_uri=os.getenv('SPOTIFY_REDIRECT_URI', 'http://localhost:8888/callback'),
                scope=scope
            )
            
            # Get access token
            token_info = sp_oauth.get_access_token()
            if not token_info:
                raise Exception("Failed to get Spotify access token")
            
            return spotipy.Spotify(auth=token_info['access_token'])
            
        except Exception as e:
            print(f"Error setting up Spotify client: {e}")
            print("Please make sure your .env file has correct Spotify credentials")
            raise
    
    def play_song(self, song_name: str) -> Dict[str, Any]:
        """
        Play a song on Spotify by searching for it.
        
        Args:
            song_name (str): The name of the song to play
            
        Returns:
            Dict containing the result of the operation
        """
        try:
            print(f"🎵 Searching for: {song_name}")
            
            # Search for the song
            results = self.spotify.search(q=song_name, type='track', limit=1)
            
            if not results['tracks']['items']:
                return {
                    "success": False,
                    "message": f"Sorry, I couldn't find '{song_name}' on Spotify.",
                    "song_name": song_name
                }
            
            # Get the first result
            track = results['tracks']['items'][0]
            track_name = track['name']
            artist_name = track['artists'][0]['name']
            track_uri = track['uri']
            
            print(f"🎶 Found: {track_name} by {artist_name}")
            
            # Get available devices
            devices = self.spotify.devices()
            if not devices['devices']:
                return {
                    "success": False,
                    "message": "No Spotify devices found. Please make sure Spotify is open and playing on a device.",
                    "song_name": song_name
                }
            
            # Play the song on the first available device
            device_id = devices['devices'][0]['id']
            self.spotify.start_playback(device_id=device_id, uris=[track_uri])
            
            return {
                "success": True,
                "message": f"Now playing: {track_name} by {artist_name}",
                "song_name": song_name,
                "track_name": track_name,
                "artist_name": artist_name
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"Error playing song: {str(e)}",
                "song_name": song_name
            }
    
    def chat_with_agent(self, user_input: str) -> str:
        """
        Process user input through the AI agent and execute any function calls.
        
        Args:
            user_input (str): The user's natural language input
            
        Returns:
            str: The agent's response
        """
        try:
            # Create the chat completion with function calling
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",  # Using a cost-effective model for demo
                messages=[
                    {
                        "role": "system", 
                        "content": """You are a helpful Spotify assistant. You can help users play songs on Spotify. 
                        When a user asks you to play a song, use the play_song function. 
                        Be friendly and enthusiastic about music!"""
                    },
                    {"role": "user", "content": user_input}
                ],
                functions=self.functions,
                function_call="auto"
            )
            
            message = response.choices[0].message
            
            # Check if the model wants to call a function
            if message.function_call:
                function_name = message.function_call.name
                
                if function_name == "play_song":
                    try:
                        # Extract arguments
                        args = json.loads(message.function_call.arguments)
                        song_name = args.get("song_name", "")
                        
                        if not song_name:
                            return "❌ Sorry, I couldn't understand which song you want to play. Please try again with a specific song name."
                        
                        # Call the function
                        result = self.play_song(song_name)
                    except json.JSONDecodeError as e:
                        return f"❌ Error parsing song request: {str(e)}"
                    except Exception as e:
                        return f"❌ Error processing request: {str(e)}"
                    
                    # Create a response based on the result
                    if result["success"]:
                        return f"🎵 {result['message']}"
                    else:
                        return f"❌ {result['message']}"
                else:
                    return "I don't know how to handle that function."
            else:
                # Return the model's response if no function call
                return message.content
                
        except Exception as e:
            return f"Sorry, I encountered an error: {str(e)}"
    
    def run_interactive_demo(self):
        """Run an interactive demo of the Spotify Agent."""
        print("🎵 Welcome to the Spotify AI Agent Demo!")
        print("=" * 50)
        print("This agent can play songs on Spotify using natural language.")
        print("Try saying things like:")
        print("  - 'Play Bohemian Rhapsody'")
        print("  - 'Play some jazz music'")
        print("  - 'Play Imagine by John Lennon'")
        print("  - 'Play the latest Taylor Swift song'")
        print("\nType 'quit' to exit.\n")
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("👋 Thanks for using the Spotify Agent! Goodbye!")
                    break
                
                if not user_input:
                    continue
                
                print("Agent: ", end="")
                response = self.chat_with_agent(user_input)
                print(response)
                print()  # Add spacing
                
            except KeyboardInterrupt:
                print("\n👋 Thanks for using the Spotify Agent! Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")

def main():
    """Main function to run the Spotify Agent demo."""
    try:
        # Check for required environment variables
        required_vars = ['OPENAI_API_KEY', 'SPOTIFY_CLIENT_ID', 'SPOTIFY_CLIENT_SECRET']
        missing_vars = [var for var in required_vars if not os.getenv(var)]
        
        if missing_vars:
            print("❌ Missing required environment variables:")
            for var in missing_vars:
                print(f"   - {var}")
            print("\nPlease check your .env file and make sure all required variables are set.")
            print("See .env.example for reference.")
            return
        
        # Create and run the agent
        agent = SpotifyAgent()
        agent.run_interactive_demo()
        
    except Exception as e:
        print(f"❌ Failed to start Spotify Agent: {e}")
        print("\nTroubleshooting tips:")
        print("1. Make sure your .env file exists and has the correct credentials")
        print("2. Ensure Spotify is open and playing on a device")
        print("3. Check that your Spotify app has the correct redirect URI configured")

if __name__ == "__main__":
    main()
