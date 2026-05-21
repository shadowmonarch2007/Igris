# Igris - Your Personal AI Assistant

Igris is a voice-controlled AI assistant that responds to the wake word "arise" and refers to you as "my liege". It can help you open applications, search the web, create notes, and perform various tasks through voice commands.

## Features

- Voice recognition and response
- Wake word activation ("arise")
- Formal addressing style ("my liege")
- Application launching
- Web search
- Time and date information
- Note creation
- Weather information
- Screenshot capability
- Customizable preferences
- Customizable responses
- More applications supported

## Installation

1. Clone this repository:
```
git clone https://github.com/yourusername/igris.git
cd igris
```

2. Install dependencies:
```
pip install -r requirements.txt
```

3. Ensure you have the necessary audio dependencies for PyAudio:
```
sudo apt-get install portaudio19-dev python-pyaudio
```

4. Create a `.env` file in the project root and add your OpenWeatherMap API key:
```
OPENWEATHER_API_KEY=your_api_key_here
```

## Usage

Run Igris by executing:
```
python igris.py
```

### Voice Commands

Activate Igris by saying "arise", then issue your command. You can also directly address Igris by name.

Examples:
- "Arise" (wait for response) "Open browser"
- "Igris, what time is it?"
- "Arise" (wait for response) "Search for natural language processing"
- "Igris, make a note buy groceries tomorrow"
- "Arise" (wait for response) "Who are you?"
- "Igris, what's the weather like?"
- "Arise" (wait for response) "Take a screenshot"
- "Igris, set preference weather_location New York"
- "Arise" (wait for response) "Open calculator"

### Supported Applications

- Browser (Firefox)
- Terminal (GNOME Terminal)
- Files (Nautilus)
- Code Editor (VS Code)
- Music Player (Rhythmbox)
- Notes (Gedit)
- Calculator
- System Settings
- Camera
- Screenshot Tool
- Calendar
- Email Client

### User Preferences

Igris maintains user preferences in `~/Igris/preferences.json`. You can modify these preferences through voice commands or by editing the file directly.

Available preferences:
- default_browser
- default_terminal
- default_editor
- weather_location
- temperature_unit (celsius/fahrenheit)
- voice_speed
- voice_volume

## Customization

You can customize Igris by:
- Adding new applications to the `applications` dictionary
- Creating new command handlers in the `process_command` method
- Adding more acknowledgment phrases
- Modifying the voice settings
- Adding new preferences
- Creating new features

## Future Improvements

- Calendar integration
- Email functionality
- Task management
- Smart home control
- AI conversation capabilities
- Music control
- System monitoring
- Custom wake word support
- Multi-language support

## License

MIT License

## Acknowledgments

- Built with Python, pyttsx3, and SpeechRecognition
- Weather data provided by OpenWeatherMap API
- Inspired by fictional AI assistants 