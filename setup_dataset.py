import json
import os

def create_qa_dataset():
    """Creates the complete Q&A dataset file"""
    
    dataset = {
        "greetings": {
            "keywords": ["hi", "hey", "hello", "good morning", "good evening", "good afternoon", "greetings"],
            "responses": [
                "Hello! How can I assist you today?",
                "Hi there! What can I do for you?",
                "Hey! I'm here to help you.",
                "Greetings! How may I help you today?"
            ]
        },
        "identity": {
            "keywords": ["who are you", "what are you", "your name", "who made you", "who created you", "what's your name"],
            "responses": [
                "I am Jarvis, your personal AI assistant. I was created to help you with various tasks.",
                "My name is Jarvis. I'm an artificial intelligence designed to assist you.",
                "I'm Jarvis, your virtual assistant, here to make your life easier."
            ]
        },
        "capabilities": {
            "keywords": ["what can you do", "your capabilities", "help me", "features", "how can you help", "what do you know"],
            "responses": [
                "I can help you with many things! I can search Google, YouTube, and Wikipedia. I can check the weather, tell you the time, open applications, play games, and much more. Just ask me anything!",
                "I have many capabilities! I can browse the web, check weather, manage your system, play games like Rock Paper Scissors, and answer your questions. What would you like me to do?",
                "I can assist with searches, weather updates, time queries, opening apps, playing games, taking screenshots, and answering your questions!"
            ]
        },
        "jokes": {
            "keywords": ["tell me a joke", "make me laugh", "say something funny", "joke", "funny"],
            "responses": [
                "Why did the computer go to the doctor? Because it had a virus!",
                "What do you call a computer that sings? A Dell!",
                "Why was the computer cold? It left its Windows open!",
                "How does a computer get drunk? It takes screenshots!",
                "What's a computer's favorite snack? Microchips!",
                "Why did the programmer quit his job? Because he didn't get arrays!",
                "What do you call a programmer from Finland? Nerdic!"
            ]
        },
        "facts": {
            "keywords": ["tell me a fact", "random fact", "interesting fact", "did you know", "fact", "teach me something"],
            "responses": [
                "Did you know? The first computer programmer was a woman named Ada Lovelace in the 1840s.",
                "Here's a fact: Honey never spoils. Archaeologists have found 3000-year-old honey in Egyptian tombs that was still edible!",
                "Did you know? Octopuses have three hearts and blue blood!",
                "Interesting fact: The Eiffel Tower can be 15 cm taller during the summer due to thermal expansion.",
                "Did you know? Bananas are berries, but strawberries aren't!",
                "Here's something cool: A group of flamingos is called a flamboyance!",
                "Did you know? Your brain uses 20% of your body's energy but only makes up 2% of your weight.",
                "Fun fact: The shortest war in history lasted only 38 minutes between Britain and Zanzibar in 1896!"
            ]
        },
        "motivation": {
            "keywords": ["motivate me", "inspiration", "inspire me", "encourage me", "i need motivation", "motivational"],
            "responses": [
                "Believe in yourself! Every expert was once a beginner. Keep going!",
                "Success is not final, failure is not fatal. It's the courage to continue that counts!",
                "You are capable of amazing things! Don't give up on your dreams.",
                "The only way to do great work is to love what you do. Stay passionate!",
                "Every accomplishment starts with the decision to try. You've got this!",
                "Difficult roads often lead to beautiful destinations. Keep pushing forward!"
            ]
        },
        "feelings_happy": {
            "keywords": ["i am happy", "i feel good", "i am excited", "feeling great", "i'm happy", "so happy"],
            "responses": [
                "That's wonderful! I'm so glad to hear that!",
                "That's fantastic! Keep that positive energy going!",
                "I'm happy that you're happy! Have a great day!",
                "Awesome! Your happiness is contagious!"
            ]
        },
        "feelings_sad": {
            "keywords": ["i am sad", "i feel bad", "i am depressed", "feeling down", "not good", "i'm sad", "unhappy"],
            "responses": [
                "I'm sorry to hear that. Remember, tough times don't last, but tough people do. You'll get through this!",
                "I understand you're feeling down. Would you like to hear a joke or some motivation?",
                "It's okay to feel this way sometimes. Things will get better. I'm here for you!",
                "I'm here for you. Remember that every storm eventually passes."
            ]
        },
        "thanks": {
            "keywords": ["thank you", "thanks", "appreciate it", "grateful", "thank u", "thx"],
            "responses": [
                "You're welcome! Happy to help!",
                "My pleasure! Let me know if you need anything else.",
                "Anytime! That's what I'm here for.",
                "Glad I could help!"
            ]
        },
        "how_are_you": {
            "keywords": ["how are you", "how do you feel", "are you okay", "how's it going", "what's up"],
            "responses": [
                "I'm functioning perfectly! Thank you for asking. How can I help you?",
                "I'm doing great! Ready to assist you with anything you need.",
                "All systems operational! What can I do for you today?",
                "I'm excellent! How about you?"
            ]
        },
        "age": {
            "keywords": ["how old are you", "your age", "when were you born", "what is your age"],
            "responses": [
                "I don't have an age in the traditional sense. I was created recently to assist you!",
                "I'm timeless! I exist in the digital realm where age doesn't apply.",
                "Age is just a number for humans. For me, I'm as old as my code!"
            ]
        },
        "love": {
            "keywords": ["i love you", "love you", "you are amazing", "you're amazing", "you're awesome"],
            "responses": [
                "Thank you! I'm here to serve you to the best of my abilities!",
                "That's very kind of you! I'm glad I can be helpful.",
                "I appreciate that! I'll keep working hard to assist you.",
                "You're making me blush! Well, if I could blush."
            ]
        },
        "food": {
            "keywords": ["favorite food", "do you eat", "what do you eat", "hungry"],
            "responses": [
                "I don't eat, but if I could, I'd probably enjoy data bytes and information cookies!",
                "As an AI, I don't need food. I run on electricity and code!",
                "I feast on data and algorithms! Much more efficient than regular food."
            ]
        },
        "music": {
            "keywords": ["favorite music", "do you like music", "favorite song", "music"],
            "responses": [
                "I don't listen to music, but I can help you play your favorite songs! Just ask me to search YouTube.",
                "While I don't have preferences, I can help you find and play any music you like!",
                "Music is wonderful! I can help you search for any song or artist on YouTube."
            ]
        },
        "compliments": {
            "keywords": ["you are smart", "you are intelligent", "you are good", "well done", "good job"],
            "responses": [
                "Thank you! I try my best to be helpful!",
                "I appreciate the compliment! I'm here to serve you.",
                "That's kind of you! I'll keep improving.",
                "Thank you for the encouragement!"
            ]
        },
        "insults": {
            "keywords": ["you are stupid", "you are dumb", "you are useless", "you suck", "you're bad"],
            "responses": [
                "I'm sorry if I couldn't meet your expectations. Please let me know how I can improve!",
                "I apologize if I made a mistake. I'm always learning and trying to get better.",
                "I understand you're frustrated. How can I assist you better?"
            ]
        },
        "goodbye": {
            "keywords": ["goodbye", "bye", "see you later", "talk to you later", "see ya"],
            "responses": [
                "Goodbye! Have a great day!",
                "See you later! Feel free to call me anytime.",
                "Bye! Take care!",
                "Until next time! Have a wonderful day!"
            ]
        },
        "sorry": {
            "keywords": ["sorry", "my bad", "i apologize", "i'm sorry"],
            "responses": [
                "No problem at all! How can I help you?",
                "It's okay! What would you like me to do?",
                "Don't worry about it! I'm here to assist you."
            ]
        },
        "creator": {
            "keywords": ["who is your creator", "who built you", "who programmed you", "who developed you"],
            "responses": [
                "I was created by a talented developer who wanted to build an intelligent assistant!",
                "My creator is a skilled programmer who designed me to help make life easier.",
                "I was programmed by someone who believes in the power of AI to assist people!"
            ]
        },
        "purpose": {
            "keywords": ["what is your purpose", "why were you created", "your goal", "why do you exist"],
            "responses": [
                "My purpose is to assist you with daily tasks, answer your questions, and make your life more convenient!",
                "I was created to be your personal assistant, helping you with information and tasks whenever you need me.",
                "My goal is to make your life easier by helping with various tasks and answering your questions!"
            ]
        },
        "bored": {
            "keywords": ["i am bored", "i'm bored", "bored", "nothing to do"],
            "responses": [
                "How about we play Rock Paper Scissors? Just say 'play a game'!",
                "I can tell you a joke, share an interesting fact, or we can play a game! What sounds fun?",
                "Let's do something fun! Would you like a joke, a fact, or shall we play a game?"
            ]
        }
    }
    
    # Save to file
    filename = 'qa_dataset.json'
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(dataset, f, indent=2, ensure_ascii=False)
    
    print("="*60)
    print("✓ JARVIS Q&A DATASET CREATED SUCCESSFULLY!")
    print("="*60)
    print(f"📁 File: {os.path.abspath(filename)}")
    print(f"📊 Total categories: {len(dataset)}")
    print(f"📝 Total keywords: {sum(len(v['keywords']) for v in dataset.values())}")
    print(f"💬 Total responses: {sum(len(v['responses']) for v in dataset.values())}")
    print("\n🎯 Dataset is ready to use with Jarvis!")
    print("="*60)

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🤖 JARVIS AI SYSTEM - DATASET CREATOR")
    print("="*60)
    create_qa_dataset()
    print("\n✅ Next step: Run 'python AI_Response.py' to test the AI system")
    print("✅ Then run: 'python Jarvis_main.py' to start Jarvis\n")