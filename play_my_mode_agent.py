# ======= Imports =======
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# ======= Initialize OpenAI client =======
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))  # Replace with your key

# ======= Function to be wrapped =======
def play_song(song_name: str):
    """
    Stub function for demonstration.
    Replace this with actual Spotify API calls.
    """
    print(f"Now playing: {song_name}")
    return f"Agent played: {song_name}"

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
