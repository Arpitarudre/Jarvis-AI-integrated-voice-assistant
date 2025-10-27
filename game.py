import pyttsx3
import speech_recognition as sr
import random

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty("rate", 170)

def speak(audio):
    print(f"🔊 Jarvis: {audio}")
    engine.say(audio)
    engine.runAndWait()

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening.....")
        r.pause_threshold = 1
        r.energy_threshold = 300
        audio = r.listen(source, 0, 4)

    try:
        print("🔍 Recognizing..")
        query = r.recognize_google(audio, language='en-in')
        print(f"📝 You Said: {query}\n")
    except Exception as e:
        print("❌ Say that again")
        return "None"
    return query

def game_play():
    speak("Let's Play ROCK PAPER SCISSORS!")
    print("\n" + "="*50)
    print("🎮 ROCK PAPER SCISSORS GAME")
    print("="*50)
    print("Best of 5 rounds!")
    print("Say: 'rock', 'paper', or 'scissors'\n")
    
    Me_score = 0
    Com_score = 0
    
    for round_num in range(1, 6):
        print(f"\n--- ROUND {round_num} ---")
        speak(f"Round {round_num}. Make your choice!")
        
        choose = ("rock", "paper", "scissors")
        com_choose = random.choice(choose)
        
        # Get player's choice
        query = takeCommand().lower()
        
        # Handle invalid input
        if query == "none" or query not in ["rock", "paper", "scissors", "scissor"]:
            speak("I didn't catch that. Let me choose rock for you.")
            query = "rock"
        
        # Normalize "scissor" to "scissors"
        if query == "scissor":
            query = "scissors"
        
        print(f"You chose: {query}")
        print(f"I chose: {com_choose}")
        
        # Determine winner
        if query == com_choose:
            speak(f"{com_choose}. It's a tie!")
            result = "TIE"
        elif (query == "rock" and com_choose == "scissors") or \
             (query == "paper" and com_choose == "rock") or \
             (query == "scissors" and com_choose == "paper"):
            speak(f"{com_choose}. You win this round!")
            Me_score += 1
            result = "YOU WIN"
        else:
            speak(f"{com_choose}. I win this round!")
            Com_score += 1
            result = "I WIN"
        
        print(f"Result: {result}")
        print(f"Score - You: {Me_score} | Jarvis: {Com_score}")
    
    # Final results
    print("\n" + "="*50)
    print("🏆 GAME OVER!")
    print("="*50)
    print(f"FINAL SCORE - You: {Me_score} | Jarvis: {Com_score}")
    
    if Me_score > Com_score:
        speak(f"Congratulations! You won the game with {Me_score} points!")
        print("🎉 YOU ARE THE CHAMPION!")
    elif Com_score > Me_score:
        speak(f"I won the game with {Com_score} points. Better luck next time!")
        print("🤖 JARVIS WINS!")
    else:
        speak("It's a tie! We're equally matched!")
        print("🤝 IT'S A DRAW!")
    
    print("="*50 + "\n")