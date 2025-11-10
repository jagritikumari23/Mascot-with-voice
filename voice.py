from elevenlabs import ElevenLabs, play

# Replace with your API key
client = ElevenLabs(api_key="YOUR_API_KEY")

# Generate voice
audio = client.generate(
    text="Hello! I’m your anime mascot, nice to meet you!",
    voice="Rachel",   # try Rachel, Bella, Domi, Clyde...
    model="eleven_multilingual_v2"
)

# Play the audio
play(audio)
