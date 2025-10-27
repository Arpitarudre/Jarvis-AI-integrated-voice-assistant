import datetime
import webbrowser
import pyttsx3
import speech_recognition as sr
import requests
from bs4 import BeautifulSoup
import os
import pyautogui
import random
from plyer import notification
from pygame import mixer
import speedtest
from AI_response import AIResponse

# Initialize AI Response System
print("Initializing Jarvis AI System...")
ai_brain = AIResponse()

# Password authentication with file creation if not exists
for i in range(3):
    a = input("Enter Password to open Jarvis :- ")
    
    # Create password file if it doesn't exist
    if not os.path.exists("password.txt"):
        with open("password.txt", "w") as pw_file:
            pw_file.write("arpita")
        print("Password file created with default password: arpita")
    
    # Read password
    with open("password.txt", "r") as pw_file:
        pw = pw_file.read().strip()
    
    if a == pw:
        print("=" * 50)
        print("✓ WELCOME SIR ! PLZ SPEAK [HELLO] TO LOAD ME UP")
        print("=" * 50)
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

def process_query(query):
    """Process query through AI Response system first"""
    # Try to get response from AI dataset
    ai_response = ai_brain.get_response(query)
    
    if ai_response:
        speak(ai_response)
        return True  # Query handled by AI
    return False  # Query not handled, continue to other commands

if __name__ == "__main__":
    print("\n🎤 Say 'HELLO' or 'WAKE UP' to activate Jarvis...")
    speak("Say hello or wake up to activate me")
    
    while True:
        query = takeCommand().lower()
        
        if "hello" in query or "wake up" in query:
            from GreetMe import greetMe
            greetMe()
            break  # Exit the waiting loop
    
    # Main active loop
    while True:
        query = takeCommand().lower()
        
        # Exit/Sleep commands
        if "go to sleep" in query:
            speak("Ok sir, You can call me anytime")
            speak("Say hello or wake up to activate me again")
            # Go back to waiting mode
            while True:
                query = takeCommand().lower()
                if "hello" in query or "wake up" in query:
                    from GreetMe import greetMe
                    greetMe()
                    break
            continue
        
        elif "finally sleep" in query or "exit" in query or "quit" in query:
            speak("Going to sleep, sir. Have a great day!")
            exit()
        
        # First, try to process through AI Response System
        elif process_query(query):
            continue  # If AI handled it, move to next query
        
        # Password Management
        elif "change password" in query:
            speak("What's the new password")
            new_pw = input("Enter the new password\n")
            with open("password.txt", "w") as new_password:
                new_password.write(new_pw)
            speak("Done sir")
            speak(f"Your new password is {new_pw}")

        # Game
        elif "play a game" in query or "play game" in query:
            from game import game_play
            game_play()
        
        # Search commands
        elif "google" in query:
            try:
                from SearchNow import searchGoogle
                searchGoogle(query)
            except ImportError:
                speak("Searching on Google")
                search_term = query.replace("google", "").replace("search", "").strip()
                webbrowser.open(f"https://www.google.com/search?q={search_term}")
                
        elif "youtube" in query:
            try:
                from SearchNow import searchYoutube
                searchYoutube(query)
            except ImportError:
                speak("Searching on YouTube")
                search_term = query.replace("youtube", "").replace("search", "").strip()
                webbrowser.open(f"https://www.youtube.com/results?search_query={search_term}")
                
        elif "wikipedia" in query:
            try:
                from SearchNow import searchWikipedia
                searchWikipedia(query)
            except ImportError:
                speak("Searching on Wikipedia")
                search_term = query.replace("wikipedia", "").replace("search", "").strip()
                webbrowser.open(f"https://en.wikipedia.org/wiki/{search_term}")
        
        # Open/Close commands
        elif "open" in query and "google" not in query and "youtube" not in query:
            try:
                from Dictapp import openappweb
                openappweb(query)
            except ImportError:
                speak("Opening application")
                app_name = query.replace("open", "").replace("jarvis", "").strip()
                pyautogui.press("super")
                pyautogui.typewrite(app_name)
                pyautogui.sleep(2)
                pyautogui.press("enter")
                
        elif "close" in query:
            try:
                from Dictapp import closeappweb
                closeappweb(query)
            except ImportError:
                speak("Closing application")
                pyautogui.hotkey('alt', 'f4')

        # Weather/Temperature
        elif "temperature" in query or "weather" in query:
            city = ""
            if "in" in query:
                words = query.split("in")
                city = words[-1].strip()
            else:
                speak("Which city's temperature do you want to know?")
                city = input("Which city's temperature? ").strip()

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
                print(f"Error: {e}")
        
        # Time
        elif "time" in query and "what" in query:
            strTime = datetime.datetime.now().strftime("%I:%M %p")    
            speak(f"Sir, the time is {strTime}")
        
        # Date
        elif "date" in query and ("what" in query or "today" in query):
            today = datetime.datetime.now()
            date_str = today.strftime("%B %d, %Y")
            day = today.strftime("%A")
            speak(f"Today is {day}, {date_str}")
        
        # Screenshot
        elif "screenshot" in query or "take screenshot" in query:
            speak("Taking screenshot")
            screenshot = pyautogui.screenshot()
            screenshot.save("screenshot.png")
            speak("Screenshot saved as screenshot.png")
        
        # Volume control
        elif "increase volume" in query or "volume up" in query:
            speak("Increasing volume")
            for i in range(5):
                pyautogui.press("volumeup")
        
        elif "decrease volume" in query or "volume down" in query:
            speak("Decreasing volume")
            for i in range(5):
                pyautogui.press("volumedown")
        
        elif "mute" in query:
            speak("Muting volume")
            pyautogui.press("volumemute")
        
        # Internet Speed Test
        elif "internet speed" in query or "speed test" in query:
            speak("Checking internet speed. This may take a moment.")
            try:
                st = speedtest.Speedtest()
                download_speed = st.download() / 1_000_000  # Convert to Mbps
                upload_speed = st.upload() / 1_000_000
                speak(f"Download speed is {download_speed:.2f} megabits per second")
                speak(f"Upload speed is {upload_speed:.2f} megabits per second")
            except Exception as e:
                speak("Sorry, I couldn't check the internet speed")
        
        # System commands
        elif "shutdown system" in query:
            speak("Are you sure you want to shutdown?")
            shutdown = input("Do you wish to shutdown your computer? (yes/no): ")
            if shutdown.lower() == "yes":
                speak("Shutting down the system")
                os.system("shutdown /s /t 1")
            else:
                speak("Shutdown cancelled")
        
        elif "restart system" in query:
            speak("Are you sure you want to restart?")
            restart = input("Do you wish to restart your computer? (yes/no): ")
            if restart.lower() == "yes":
                speak("Restarting the system")
                os.system("shutdown /r /t 1")
            else:
                speak("Restart cancelled")
        
        # If nothing matches
        else:
            speak("I'm not sure how to help with that. Can you please rephrase?")