import datetime
import webbrowser
import pyttsx3
import speech_recognition as sr
import requests
from bs4 import BeautifulSoup
import os
import pyautogui
import random

# Password authentication
for i in range(3):
    a = input("Enter Password to open Jarvis :- ")
    
    if not os.path.exists("password.txt"):
        with open("password.txt", "w") as pw_file:
            pw_file.write("arpita")
        print("Password file created with default password: arpita")
    
    with open("password.txt", "r") as pw_file:
        pw = pw_file.read().strip()
    
    if a == pw:
        print("="*50)
        print("✓ WELCOME SIR ! PLZ SPEAK [HELLO] TO LOAD ME UP")
        print("="*50)
        break
    elif i == 2 and a != pw:
        print("❌ Too many incorrect attempts. Exiting...")
        exit()
    elif a != pw:
        print("❌ Incorrect password. Try Again")

# Text-to-speech engine setup
engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 170)

def speak(audio):
    """Convert text to speech"""
    print(f"🔊 Jarvis: {audio}")
    engine.say(audio)
    engine.runAndWait()

def takeCommand():
    """Listen to microphone and convert speech to text"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎤 Listening.....")
        r.pause_threshold = 1
        r.energy_threshold = 300
        audio = r.listen(source, 0, 4)

    try:
        print("🔍 Understanding..")
        query = r.recognize_google(audio, language='en-in')
        print(f"📝 You Said: {query}\n")
    except Exception as e:
        print("❌ Say that again")
        return "None"
    return query

if __name__ == "__main__":
    print("\n🎤 Say 'HELLO' or 'WAKE UP' to activate Jarvis...")
    speak("Say hello or wake up to activate me")
    
    # Wait for activation
    while True:
        query = takeCommand().lower()
        if "hello" in query or "wake up" in query:
            from GreetMe import greetMe
            greetMe()
            break
    
    # Main active loop
    while True:
        query = takeCommand().lower()
        
        # Exit commands
        if "finally sleep" in query or "exit" in query or "quit" in query:
            speak("Going to sleep, sir. Have a great day!")
            exit()
        
        # Basic responses
        elif "who are you" in query:
            speak("I am Jarvis, your personal AI assistant")
        
        elif "how are you" in query:
            speak("I'm functioning perfectly, sir. How can I help you?")
        
        elif "tell me a joke" in query:
            jokes = [
                "Why did the computer go to the doctor? Because it had a virus!",
                "What do you call a computer that sings? A Dell!",
                "Why was the computer cold? It left its Windows open!"
            ]
            speak(random.choice(jokes))
        
        elif "thank you" in query or "thanks" in query:
            speak("You're welcome, sir!")
        
        # Time
        elif "time" in query:
            strTime = datetime.datetime.now().strftime("%I:%M %p")    
            speak(f"Sir, the time is {strTime}")
        
        # Date
        elif "date" in query:
            today = datetime.datetime.now()
            date_str = today.strftime("%B %d, %Y")
            day = today.strftime("%A")
            speak(f"Today is {day}, {date_str}")
        
        # Google search
        elif "google" in query:
            speak("Searching on Google")
            search_term = query.replace("google", "").replace("search", "").strip()
            webbrowser.open(f"https://www.google.com/search?q={search_term}")
        
        # YouTube search
        elif "youtube" in query:
            speak("Searching on YouTube")
            search_term = query.replace("youtube", "").replace("search", "").strip()
            webbrowser.open(f"https://www.youtube.com/results?search_query={search_term}")
        
        # Open application
        elif "open" in query:
            speak("Opening application")
            app_name = query.replace("open", "").replace("jarvis", "").strip()
            pyautogui.press("super")
            pyautogui.typewrite(app_name)
            pyautogui.sleep(2)
            pyautogui.press("enter")
        
        # Weather
        elif "temperature" in query or "weather" in query:
            speak("Which city's temperature do you want to know?")
            city = input("Which city? ").strip()
            
            try:
                search = f"temperature in {city}"
                url = f"https://www.google.com/search?q={search}"
                r = requests.get(url)
                data = BeautifulSoup(r.text, "html.parser")
                temp = data.find("div", class_="BNeawe")
                if temp:
                    speak(f"Current temperature in {city} is {temp.text}")
                else:
                    speak(f"Sorry, I couldn't find the temperature for {city}")
            except Exception as e:
                speak("Sorry, I couldn't fetch the weather information")
        
        # Play game
        elif "play a game" in query:
            try:
                from game import game_play
                game_play()
            except ImportError:
                speak("Game module not found")
        
        # Screenshot
        elif "screenshot" in query:
            speak("Taking screenshot")
            screenshot = pyautogui.screenshot()
            screenshot.save("screenshot.png")
            speak("Screenshot saved")
        
        # Shutdown
        elif "shutdown system" in query:
            speak("Are you sure you want to shutdown?")
            confirm = input("Type 'yes' to confirm: ")
            if confirm.lower() == "yes":
                speak("Shutting down")
                os.system("shutdown /s /t 1")
        
        # Default response
        else:
            speak("I'm not sure how to help with that. Can you try again?")