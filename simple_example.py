#!/usr/bin/env python3
"""
Simple Example: OpenAI Function Calling with Spotify
===================================================

This is a minimal example showing the core concepts of OpenAI function calling
with Spotify integration. Perfect for understanding the basics before diving
into the full agent implementation.

This example demonstrates:
1. OpenAI SDK setup
2. Function definition
3. Function calling
4. Spotify API integration
"""

import os
import json
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def play_song(song_name: str) -> dict:
    """
    Simple function that plays a song on Spotify.
    This is the function that the AI agent will call.
    """
    try:
        # Setup Spotify client (simplified for demo)
        scope = "user-modify-playback-state"
        sp_oauth = SpotifyOAuth(
            client_id=os.getenv('SPOTIFY_CLIENT_ID'),
            client_secret=os.getenv('SPOTIFY_CLIENT_SECRET'),
            redirect_uri='http://localhost:8888/callback',
            scope=scope
        )
        
        token_info = sp_oauth.get_access_token()
        spotify = spotipy.Spotify(auth=token_info['access_token'])
        
        # Search for the song
        results = spotify.search(q=song_name, type='track', limit=1)
        
        if not results['tracks']['items']:
            return {"success": False, "message": f"Song '{song_name}' not found"}
        
        # Get the first result
        track = results['tracks']['items'][0]
        track_uri = track['uri']
        
        # Play the song
        devices = spotify.devices()
        if devices['devices']:
            device_id = devices['devices'][0]['id']
            spotify.start_playback(device_id=device_id, uris=[track_uri])
            return {
                "success": True, 
                "message": f"Now playing: {track['name']} by {track['artists'][0]['name']}"
            }
        else:
            return {"success": False, "message": "No Spotify devices found"}
            
    except Exception as e:
        return {"success": False, "message": f"Error: {str(e)}"}

def main():
    """Main function demonstrating OpenAI function calling."""
    
    # Initialize OpenAI client
    client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    
    # Define the function schema for OpenAI
    functions = [
        {
            "name": "play_song",
            "description": "Play a song on Spotify",
            "parameters": {
                "type": "object",
                "properties": {
                    "song_name": {
                        "type": "string",
                        "description": "The name of the song to play"
                    }
                },
                "required": ["song_name"]
            }
        }
    ]
    
    # Example user input
    user_input = "Play Bohemian Rhapsody by Queen"
    
    print(f"🎵 User Input: {user_input}")
    print("🤖 Processing with OpenAI...")
    
    try:
        # Call OpenAI with function calling
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a music assistant. Use the play_song function when asked to play music."},
                {"role": "user", "content": user_input}
            ],
            functions=functions,
            function_call="auto"
        )
        
        message = response.choices[0].message
        
        # Check if OpenAI wants to call a function
        if message.function_call:
            function_name = message.function_call.name
            
            try:
                args = json.loads(message.function_call.arguments)
                print(f"🔧 Function Call: {function_name}({args})")
                
                if function_name == "play_song":
                    # Execute the function
                    song_name = args.get("song_name", "")
                    if song_name:
                        result = play_song(song_name)
                        print(f"🎶 Result: {result['message']}")
                    else:
                        print("❌ No song name provided")
                else:
                    print("❌ Unknown function")
            except json.JSONDecodeError as e:
                print(f"❌ Error parsing function arguments: {e}")
            except Exception as e:
                print(f"❌ Error processing function call: {e}")
        else:
            print(f"💬 Response: {message.content}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("🚀 Simple OpenAI Function Calling Example")
    print("=" * 50)
    print("Make sure you have:")
    print("1. .env file with SPOTIFY_CLIENT_ID, SPOTIFY_CLIENT_SECRET, OPENAI_API_KEY")
    print("2. Spotify open and playing on a device")
    print("3. Required packages installed: pip install openai spotipy python-dotenv")
    print()
    
    main()
