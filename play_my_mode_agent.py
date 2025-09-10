# ======= Imports =======
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# ======= Initialize OpenAI client =======
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))  # Replace with your key

# ======= Function to be wrapped =======
import spotipy
from spotipy.oauth2 import SpotifyOAuth

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=os.getenv('SPOTIFY_CLIENT_ID'),
    client_secret=os.getenv('SPOTIFY_CLIENT_SECRET'),
    redirect_uri=os.getenv('SPOTIFY_URI'),
    scope="user-modify-playback-state user-read-playback-state"
))

def play_song(song_name):
    try:
        # Search for the song
        results = sp.search(q=song_name, limit=1, type="track")
        
        if not results["tracks"]["items"]:
            return f"❌ Song '{song_name}' not found on Spotify"
        
        track_uri = results["tracks"]["items"][0]["uri"]
        track_name = results["tracks"]["items"][0]["name"]
        artist_name = results["tracks"]["items"][0]["artists"][0]["name"]
        
        # Get available devices
        devices = sp.devices()
        
        if devices["devices"]:
            # Use the first available device
            device_id = devices["devices"][0]["id"]
            device_name = devices["devices"][0]["name"]
            sp.start_playback(device_id=device_id, uris=[track_uri])
            return f"🎵 Now playing '{track_name}' by {artist_name} on {device_name}"
        else:
            # No devices found - try to play on computer directly
            # This will work if Spotify is open on the computer
            try:
                sp.start_playback(uris=[track_uri])
                return f"🎵 Now playing '{track_name}' by {artist_name} on your computer"
            except Exception as e:
                return f"❌ No Spotify devices found. Please open Spotify on your computer and try again. Error: {str(e)}"
                
    except Exception as e:
        return f"❌ Error playing song: {str(e)}"

# def play_song(song_name: str):
#     """
#     Stub function for demonstration.
#     Replace this with actual Spotify API calls.
#     """
#     print(f"Now playing: {song_name}")
#     return f"Agent played: {song_name}"

# ======= Define the function schema for OpenAI Modules =======
tools = [
    {
        "type": "function",
        "function": {
            "name": "play_song",
            "description": "Plays a song by its name on Spotify",
            "parameters": {
                "type": "object",
                "properties": {
                    "song_name": {"type": "string", "description": "The name of the song to play"}
                },
                "required": ["song_name"]
            },
        }
    }
]

# ======= Agent interaction =======
def run_agent():
    user_input = input("You: ")

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": user_input}],
        tools=tools
    )

    # Check if the model suggested a function call
    message = response.choices[0].message
    if message.tool_calls:  # Use tool_calls instead of function_call
        function_name = message.tool_calls[0].function.name
        arguments = message.tool_calls[0].function.arguments
        # Here we just parse the arguments manually (simplest way)
        import json
        args = json.loads(arguments)
        if function_name == "play_song":
            result = play_song(args["song_name"])
            print(f"Agent: {result}")
    else:
        print(f"Agent: {message.content}")

# ======= Run the agent =======
if __name__ == "__main__":
    print("Welcome! Type something like: 'Play Bohemian Rhapsody'")
    run_agent()
