#!/usr/bin/env python3
import os
import pyttsx3
import speech_recognition as sr
import subprocess
import datetime
import random
import json
import requests
import webbrowser
import psutil
import platform
import wikipedia
import pyautogui
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Igris:
    def __init__(self):
        self.name = "Igris"
        self.wake_word = "arise"
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        
        # Dictionary mapping applications to their commands
        self.applications = {
            "browser": "firefox",
            "terminal": "gnome-terminal",
            "files": "nautilus",
            "code": "code",
            "music": "rhythmbox",
            "notes": "gedit",
            "calculator": "gnome-calculator",
            "settings": "gnome-control-center",
            "camera": "cheese",
            "screenshot": "gnome-screenshot",
            "calendar": "gnome-calendar",
            "email": "thunderbird",
            "system monitor": "gnome-system-monitor",
            "task manager": "gnome-system-monitor",
            "volume control": "pavucontrol",
            "bluetooth": "blueman-manager",
            "network": "nm-connection-editor",
        }
        
        # Responses when acknowledging commands
        self.acknowledgments = [
            "As you wish, my liege.",
            "It shall be done, my liege.",
            "Right away, my liege.",
            "At your service, my liege.",
            "Your command is my duty, my liege.",
            "I shall attend to that immediately, my liege.",
            "Your will be done, my liege.",
            "I am at your command, my liege.",
            "By your command, my liege.",
            "I shall execute your order, my liege.",
        ]
        
        # Load user preferences first
        self.load_preferences()
        # Then set up voice
        self.set_voice()
        
    def load_preferences(self):
        """Load user preferences from a JSON file"""
        self.preferences = {
            "default_browser": "firefox",
            "default_terminal": "gnome-terminal",
            "default_editor": "code",
            "weather_location": "London",
            "temperature_unit": "celsius",
            "voice_speed": 150,
            "voice_volume": 1.0,
            "system_name": platform.node(),
            "user_name": os.getenv("USER", "my liege"),
            "volume_step": 5,
            "brightness_step": 5,
        }
        
        try:
            with open(os.path.expanduser("~/Igris/preferences.json"), "r") as f:
                saved_preferences = json.load(f)
                self.preferences.update(saved_preferences)
        except FileNotFoundError:
            self.save_preferences()
            
    def save_preferences(self):
        """Save user preferences to a JSON file"""
        os.makedirs(os.path.expanduser("~/Igris"), exist_ok=True)
        with open(os.path.expanduser("~/Igris/preferences.json"), "w") as f:
            json.dump(self.preferences, f, indent=4)
            
    def set_voice(self):
        """Set voice properties"""
        voices = self.engine.getProperty('voices')
        # Try to find a deep male voice
        for voice in voices:
            if "male" in voice.name.lower():
                self.engine.setProperty('voice', voice.id)
                break
        # Set speech rate and volume from preferences
        self.engine.setProperty('rate', self.preferences["voice_speed"])
        self.engine.setProperty('volume', self.preferences["voice_volume"])
        
    def speak(self, text):
        """Speak the given text"""
        print(f"Igris: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
        
    def listen(self):
        """Listen for user commands"""
        with sr.Microphone() as source:
            print("Listening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = self.recognizer.listen(source)
            
        try:
            command = self.recognizer.recognize_google(audio).lower()
            print(f"You said: {command}")
            return command
        except sr.UnknownValueError:
            print("Sorry, I didn't understand that.")
            return ""
        except sr.RequestError:
            print("Could not request results. Check your network connection.")
            return ""
            
    def acknowledge(self):
        """Return a random acknowledgment phrase"""
        return random.choice(self.acknowledgments)
        
    def open_application(self, app_name):
        """Open the specified application"""
        if app_name in self.applications:
            self.speak(self.acknowledge())
            try:
                subprocess.Popen(self.applications[app_name], shell=True)
                return True
            except Exception as e:
                self.speak(f"I apologize, my liege. I could not open {app_name}.")
                print(f"Error: {e}")
                return False
        else:
            self.speak(f"I'm sorry, my liege. I don't know how to open {app_name}.")
            return False
            
    def get_time(self):
        """Get the current time"""
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        self.speak(f"It is {current_time}, my liege.")
        
    def get_date(self):
        """Get the current date"""
        current_date = datetime.datetime.now().strftime("%A, %B %d, %Y")
        self.speak(f"Today is {current_date}, my liege.")
        
    def search_web(self, query):
        """Open browser with search query"""
        search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        self.speak(f"Searching for {query}, my liege.")
        webbrowser.open(search_url)
        
    def create_note(self, note_content):
        """Create a note with the given content"""
        notes_dir = os.path.expanduser("~/Igris/notes")
        os.makedirs(notes_dir, exist_ok=True)
        
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{notes_dir}/note_{timestamp}.txt"
        
        with open(filename, "w") as f:
            f.write(note_content)
            
        self.speak(f"I have created a note for you, my liege.")
        return filename
        
    def get_weather(self):
        """Get weather information for the configured location"""
        try:
            # Using OpenWeatherMap API (requires API key in .env file)
            api_key = os.getenv("OPENWEATHER_API_KEY")
            if not api_key:
                self.speak("I apologize, my liege. I need an OpenWeatherMap API key to provide weather information.")
                return
                
            location = self.preferences["weather_location"]
            url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric"
            response = requests.get(url)
            data = response.json()
            
            if response.status_code == 200:
                temp = data["main"]["temp"]
                if self.preferences["temperature_unit"] == "fahrenheit":
                    temp = (temp * 9/5) + 32
                temp = round(temp, 1)
                
                description = data["weather"][0]["description"]
                humidity = data["main"]["humidity"]
                
                self.speak(f"The weather in {location} is {description} with a temperature of {temp} degrees {self.preferences['temperature_unit']} and {humidity}% humidity, my liege.")
            else:
                self.speak("I apologize, my liege. I could not retrieve the weather information.")
        except Exception as e:
            self.speak("I apologize, my liege. There was an error getting the weather information.")
            print(f"Error: {e}")
            
    def take_screenshot(self):
        """Take a screenshot"""
        try:
            self.speak("Taking a screenshot, my liege.")
            subprocess.Popen("gnome-screenshot", shell=True)
            return True
        except Exception as e:
            self.speak("I apologize, my liege. I could not take the screenshot.")
            print(f"Error: {e}")
            return False
            
    def set_preference(self, key, value):
        """Set a user preference"""
        if key in self.preferences:
            self.preferences[key] = value
            self.save_preferences()
            self.speak(f"I have updated your preference for {key}, my liege.")
            return True
        else:
            self.speak(f"I apologize, my liege. I don't recognize the preference '{key}'.")
            return False
            
    def get_system_info(self):
        """Get system information"""
        try:
            cpu_percent = psutil.cpu_percent()
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            info = f"System information for {self.preferences['system_name']}, my liege:\n"
            info += f"CPU Usage: {cpu_percent}%\n"
            info += f"Memory Usage: {memory.percent}%\n"
            info += f"Disk Usage: {disk.percent}%\n"
            info += f"Operating System: {platform.system()} {platform.release()}"
            
            self.speak(info)
        except Exception as e:
            self.speak("I apologize, my liege. I could not retrieve the system information.")
            print(f"Error: {e}")
            
    def wikipedia_search(self, query):
        """Search Wikipedia"""
        try:
            self.speak(f"Searching Wikipedia for {query}, my liege.")
            result = wikipedia.summary(query, sentences=2)
            self.speak(result)
        except Exception as e:
            self.speak("I apologize, my liege. I could not find that information on Wikipedia.")
            print(f"Error: {e}")
            
    def control_volume(self, action):
        """Control system volume"""
        try:
            if action == "up":
                subprocess.run(["amixer", "-D", "pulse", "sset", "Master", f"{self.preferences['volume_step']}%+"])
                self.speak("Volume increased, my liege.")
            elif action == "down":
                subprocess.run(["amixer", "-D", "pulse", "sset", "Master", f"{self.preferences['volume_step']}%-"])
                self.speak("Volume decreased, my liege.")
            elif action == "mute":
                subprocess.run(["amixer", "-D", "pulse", "sset", "Master", "toggle"])
                self.speak("Volume toggled, my liege.")
        except Exception as e:
            self.speak("I apologize, my liege. I could not control the volume.")
            print(f"Error: {e}")
            
    def process_command(self, command):
        """Process the user's command"""
        if "open" in command and any(app in command for app in self.applications):
            for app in self.applications:
                if app in command:
                    self.open_application(app)
                    break
        elif "time" in command:
            self.get_time()
        elif "date" in command:
            self.get_date()
        elif "search for" in command:
            query = command.replace("search for", "").strip()
            self.search_web(query)
        elif "note" in command:
            # Extract content after "note"
            content = command.split("note", 1)[1].strip()
            if content:
                self.create_note(content)
            else:
                self.speak("What would you like me to note, my liege?")
        elif "weather" in command:
            self.get_weather()
        elif "screenshot" in command:
            self.take_screenshot()
        elif "who are you" in command:
            self.speak("I am Igris, your loyal servant, my liege. I am here to assist you with your tasks.")
        elif "thank you" in command:
            self.speak("It is my honor to serve you, my liege.")
        elif "goodbye" in command or "bye" in command:
            self.speak("Until next time, my liege. Call upon me when you need my assistance.")
            return False
        elif "set" in command and "preference" in command:
            # Handle preference setting
            parts = command.split()
            if len(parts) >= 4:
                key = parts[2]
                value = parts[3]
                self.set_preference(key, value)
        elif "system info" in command or "system status" in command:
            self.get_system_info()
        elif "wikipedia" in command:
            query = command.replace("wikipedia", "").strip()
            if query:
                self.wikipedia_search(query)
            else:
                self.speak("What would you like me to search on Wikipedia, my liege?")
        elif "volume" in command:
            if "up" in command:
                self.control_volume("up")
            elif "down" in command:
                self.control_volume("down")
            elif "mute" in command:
                self.control_volume("mute")
            else:
                self.speak("Would you like me to increase, decrease, or mute the volume, my liege?")
        else:
            self.speak("I'm not sure how to help with that, my liege. Is there something else you would like me to do?")
        return True
        
    def run(self):
        """Main method to run the assistant"""
        self.speak("Igris has awakened. How may I serve you, my liege?")
        
        running = True
        while running:
            command = self.listen()
            
            if self.wake_word in command:
                self.speak("Yes, my liege?")
                command = self.listen()
                if command:
                    running = self.process_command(command)
            elif command:
                # If the user speaks without using the wake word, check if they're
                # addressing Igris directly
                if "igris" in command:
                    # Remove "igris" from the command
                    command = command.replace("igris", "").strip()
                    if command:
                        running = self.process_command(command)
                    else:
                        self.speak("Yes, my liege?")
                        command = self.listen()
                        if command:
                            running = self.process_command(command)
                
if __name__ == "__main__":
    assistant = Igris()
    assistant.run() 