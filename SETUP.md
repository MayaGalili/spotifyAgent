# Spotify AI Agent Setup Guide

This guide will help you set up the Spotify AI Agent for your AI class demo.

## Prerequisites

1. **Python 3.12+** (already configured in your project)
2. **Spotify Developer Account** - Get credentials at [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
3. **OpenAI API Key** - Get one at [OpenAI Platform](https://platform.openai.com/api-keys)

## Quick Setup

### 1. Install Dependencies

```bash
# Install required packages
pip install -r requirements.txt

# Or if using uv (recommended for this project)
uv sync
```

### 2. Get Spotify API Credentials

1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Click "Create App"
3. Fill in:
   - **App name**: "Spotify AI Agent Demo"
   - **App description**: "AI Agent for playing songs"
   - **Redirect URI**: `http://localhost:8888/callback`
4. Click "Save"
5. Copy your **Client ID** and **Client Secret**

### 3. Get OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/api-keys)
2. Click "Create new secret key"
3. Copy the API key (starts with `sk-`)

### 4. Create Environment File

Create a `.env` file in the project root:

```bash
# Copy the example file
cp .env.example .env
```

Then edit `.env` with your actual credentials:

```env
SPOTIFY_CLIENT_ID=your_actual_client_id_here
SPOTIFY_CLIENT_SECRET=your_actual_client_secret_here
SPOTIFY_REDIRECT_URI=http://localhost:8888/callback
OPENAI_API_KEY=your_actual_openai_api_key_here
```

### 5. Prepare Spotify

1. **Open Spotify** on your computer or phone
2. **Start playing any song** (this activates the device for the API)
3. **Keep Spotify open** while running the agent

## Running the Demo

### Interactive Mode (Recommended for Demo)

```bash
python spotify_agent.py
```

This starts an interactive chat where you can type natural language commands like:
- "Play Bohemian Rhapsody"
- "Play some jazz music"
- "Play Imagine by John Lennon"

### Programmatic Demo

```bash
python demo.py
```

This runs a predefined set of test cases to show how function calling works.

## How It Works

The agent uses **OpenAI's Function Calling** feature:

1. **User Input**: Natural language like "Play Bohemian Rhapsody"
2. **AI Analysis**: OpenAI determines this needs the `play_song` function
3. **Function Call**: The agent calls `play_song("Bohemian Rhapsody")`
4. **Spotify API**: Searches and plays the song
5. **Response**: Returns confirmation to the user

## Key Features for AI Class Demo

- ✅ **Modern OpenAI SDK** with function calling
- ✅ **Real API Integration** with Spotify
- ✅ **Natural Language Processing** - understands various ways to ask for songs
- ✅ **Error Handling** - graceful failure when songs aren't found
- ✅ **Interactive Demo** - perfect for live demonstrations
- ✅ **Clear Code Structure** - easy to understand and modify

## Troubleshooting

### "No Spotify devices found"
- Make sure Spotify is open and playing on a device
- Try playing a song manually first, then run the agent

### "Failed to get Spotify access token"
- Check your Client ID and Secret in the .env file
- Make sure the redirect URI matches exactly: `http://localhost:8888/callback`

### "OpenAI API Error"
- Verify your OpenAI API key is correct
- Check you have credits in your OpenAI account

### Import Errors
- Make sure you installed requirements: `pip install -r requirements.txt`
- Check you're using Python 3.12+

## Customization Ideas

For your AI class, you could extend this agent to:

1. **Add more functions**:
   - `pause_music()` - pause current playback
   - `skip_song()` - skip to next song
   - `get_current_song()` - show what's playing

2. **Improve the AI**:
   - Add conversation memory
   - Handle playlists and albums
   - Add music recommendations

3. **Better UI**:
   - Web interface with Gradio
   - Voice input/output
   - Mobile app

## Cost Considerations

- **OpenAI API**: ~$0.001-0.01 per request (very cheap for demos)
- **Spotify API**: Free for basic usage
- **Total cost**: Usually under $1 for a full demo session

Monitor your usage at [OpenAI Usage Dashboard](https://platform.openai.com/usage).
