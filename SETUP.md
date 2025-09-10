# Spotify AI Agent Setup Guide

This guide will help you set up the Spotify AI Agent for your AI class demo.

## Prerequisites

1. **Python 3.12+** (already configured in your project)
2. **Spotify Developer Account** - Get credentials at [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
3. **OpenAI API Key** - Get one at [OpenAI Platform](https://platform.openai.com/api-keys)

## Quick Setup

### 1. Install Dependencies

```bash
# Using uv (recommended - faster and more reliable)
uv sync

# Or using pip
pip install -r requirements.txt
```

### 2. Get Spotify API Credentials

1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Click "Create App"
3. Fill in:
   - **App name**: "Spotify AI Agent Demo"
   - **App description**: "AI Agent for playing songs"
   - **Redirect URI**: `http://127.0.0.1:8888/callback`
4. Click "Save"
5. Copy your **Client ID** and **Client Secret**

### 3. Get OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/api-keys)
2. Click "Create new secret key"
3. Copy the API key (starts with `sk-`)

### 4. Create Environment File

Create a `.env` file in the project root with your credentials:

```env
SPOTIFY_CLIENT_ID=your_actual_client_id_here
SPOTIFY_CLIENT_SECRET=your_actual_client_secret_here
SPOTIFY_URI=http://127.0.0.1:8888/callback
OPENAI_API_KEY=your_actual_openai_api_key_here
```

**Note**: The environment variable is `SPOTIFY_URI` (not `SPOTIFY_REDIRECT_URI`) to match the code.

### 5. Prepare Spotify

1. **Open Spotify** on your computer
2. **Keep Spotify open** while running the agent (no need to play anything first)

## Running the Agent

### Start the Agent

```bash
# Using uv (recommended)
uv run python play_my_mode_agent.py

# Or using python directly
python play_my_mode_agent.py
```

### Try These Commands

- "Play Bohemian Rhapsody"
- "Play some jazz music"
- "Play Imagine by John Lennon"
- "Play the latest Taylor Swift song"

## How It Works

The agent uses **OpenAI's Function Calling** feature:

1. **User Input**: Natural language like "Play Bohemian Rhapsody"
2. **AI Analysis**: OpenAI determines this needs the `play_song` function
3. **Function Call**: The agent calls `play_song("Bohemian Rhapsody")`
4. **Spotify API**: Searches and plays the song
5. **Response**: Returns confirmation to the user

## Key Features

- ✅ **Smart Device Detection** - Plays on available devices or your computer
- ✅ **Natural Language Processing** - understands various ways to ask for songs
- ✅ **Error Handling** - graceful failure when songs aren't found
- ✅ **Modern OpenAI SDK** with function calling
- ✅ **Real API Integration** with Spotify

## Troubleshooting

### "No Spotify devices found"
- Make sure Spotify is open on your computer
- The agent will try to play on your computer directly

### "Failed to get Spotify access token"
- Check your Client ID and Secret in the .env file
- Make sure the redirect URI matches exactly: `http://127.0.0.1:8888/callback`

### "OpenAI API Error"
- Verify your OpenAI API key is correct
- Check you have credits in your OpenAI account

### Import Errors
- Make sure you installed requirements: `uv sync` or `pip install -r requirements.txt`
- Check you're using Python 3.12+
- If using uv, make sure it's installed: `pip install uv`

## Cost Considerations

- **OpenAI API**: ~$0.001-0.01 per request (very cheap for demos)
- **Spotify API**: Free for basic usage
- **Total cost**: Usually under $1 for a full demo session

Monitor your usage at [OpenAI Usage Dashboard](https://platform.openai.com/usage).