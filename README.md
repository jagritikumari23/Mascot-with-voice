# Desktop Mascot Assistant

A interactive desktop mascot assistant built with Python that provides a friendly, animated interface for various desktop tasks and voice interactions.

![Mascot Preview](mascot_idle.gif)

## Features

- 🎭 Animated Desktop Mascot
- 🗣️ Voice Recognition and Response
- 💬 Interactive Speech Bubbles
- 🎵 Text-to-Speech Capabilities
- 🖱️ Drag and Drop Movement
- 📚 Wikipedia Search Integration
- 📧 Email Sending Capability
- 🔋 System Status Monitoring
- 🌐 Web Browser Integration
- 🎨 Customizable Animations

## Tech Stack

### Core Technologies
- Python 3.x
- PyQt5 (GUI Framework)
- pyttsx3 (Text-to-Speech)
- Speech Recognition
- ElevenLabs API (Advanced Voice Generation)

### Dependencies
```
PyQt5
pyttsx3
speech_recognition
wikipedia
requests
psutil
elevenlabs
```

### Additional Libraries
- `datetime` - Time management
- `smtplib` - Email functionality
- `webbrowser` - Web integration
- `os`, `sys` - System operations

## Setup and Installation

1. Clone the repository
2. Install required packages:
   ```bash
   pip install PyQt5 pyttsx3 speechrecognition wikipedia requests psutil elevenlabs
   ```
3. Set up ElevenLabs API key in `voice.py` (optional for enhanced voice features)
4. Run the mascot:
   ```bash
   python mascot_basic.py
   ```

## Usage

### Basic Controls
- **Left Click**: Activate voice command mode
- **Right Click**: Open context menu
- **Drag**: Move the mascot around the screen

### Voice Commands
The mascot responds to various voice commands including:
- "Wikipedia [topic]" - Searches Wikipedia
- "Open [youtube/google/stackoverflow]" - Opens websites
- "What's the time" - Tells current time
- "Battery status" - Reports system battery level
- "Send email" - Email functionality (requires setup)

## Files Structure

- `mascot_basic.py` - Main application file with GUI and core functionality
- `voice.py` - ElevenLabs voice integration
- `test_elevenlabs.py` - Test file for voice features
- `mascot_idle.gif` - Mascot's idle animation
- `mascot_talking.gif` - Mascot's talking animation

## Features in Detail

### Animation System
- Smooth transitions between idle and talking states
- Random idle behaviors and movements
- Customizable animation timers

### Voice Interaction
- Speech recognition using Google's speech recognition API
- Text-to-speech using pyttsx3
- Advanced voice generation using ElevenLabs API (optional)

### GUI Features
- Frameless, transparent window
- Always-on-top functionality
- Speech bubbles with fade animations
- Context menu for basic controls

## Customization

You can customize the mascot by:
1. Replacing the GIF files with your own animations
2. Modifying the speech phrases in the `random_idle_behavior` method
3. Adding new voice commands in the `handleCommand` method
4. Adjusting the animation timings and movement patterns

## Contributing

Feel free to fork the project and submit pull requests. You can help by:
- Adding new features
- Improving existing functionality
- Fixing bugs
- Enhancing documentation

## License

This project is open source and available under the MIT License.

## Note

Make sure to replace the placeholder API key in `voice.py` with your actual ElevenLabs API key if you want to use the enhanced voice features.
