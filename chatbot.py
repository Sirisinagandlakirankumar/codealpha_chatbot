import random
import re
from datetime import datetime


def clean_text(text):
    """Lowercase the text and remove punctuation."""
    return re.sub(r"[^a-z0-9\s']", "", text.lower()).strip()


def has_any(text, words):
    """Check if any keyword/phrase appears in the text (whole words only)."""
    for w in words:
        if re.search(r"\b" + re.escape(w) + r"\b", text):
            return True
    return False


def get_response(user_input):
    text = clean_text(user_input)

    if text == "":
        return "Please type something so I can reply."

    # Goodbye
    elif has_any(text, ["bye", "goodbye", "see you", "exit", "quit", "good night"]):
        return random.choice(["Goodbye!", "Bye! Take care!", "See you soon!"])

    # How are you (checked before greetings so "hi, how are you" works)
    elif has_any(text, ["how are you", "how are you doing", "how do you do", "whats up", "how is it going"]):
        return random.choice(["I'm fine, thanks!", "I'm doing great, thanks for asking!"])

    # Greetings
    elif has_any(text, ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]):
        return random.choice(["Hi!", "Hello!", "Hey there!"])

    # Name
    elif has_any(text, ["your name", "who are you", "what are you called"]):
        return "I'm a simple rule-based chatbot built with Python."

    # Capabilities / help
    elif has_any(text, ["help", "what can you do", "your features", "commands"]):
        return ("I can greet you, tell the time and date, tell a joke, "
                "and answer a few basic questions. Try asking me something!")

    # Time
    elif has_any(text, ["time", "what time is it", "current time"]):
        return "The current time is " + datetime.now().strftime("%I:%M %p") + "."

    # Date / day
    elif has_any(text, ["date", "today", "day", "what day is it"]):
        return "Today is " + datetime.now().strftime("%A, %d %B %Y") + "."

    # Jokes
    elif has_any(text, ["joke", "funny", "make me laugh"]):
        return random.choice([
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why did the computer go to the doctor? It had a virus!",
            "I would tell you a UDP joke, but you might not get it.",
        ])

    # Creator
    elif has_any(text, ["who made you", "who created you", "your creator", "who built you"]):
        return "I was created by kirankumar ,he is a python developer."

    # Age
    elif has_any(text, ["your age", "how old are you"]):
        return "I'm just a program, so I don't have an age, but I'm always learning new rules!"

    # Weather
    elif has_any(text, ["weather", "temperature", "rain", "hot", "cold"]):
        return "I can't check live weather, but a weather app will give you accurate details."

    # Python / programming
    elif has_any(text, ["python", "programming", "coding", "code"]):
        return "Python is a great language! It's simple, readable, and very powerful."

    # Thanks
    elif has_any(text, ["thanks", "thank you", "thx", "thank you very much", "thanks a lot", "thank you so much"]):
        return random.choice(["You're welcome!", "No problem!", "Happy to help!"])

    # Feelings
    elif has_any(text, ["sad", "unhappy", "depressed", "tired","feeling low", "not good", "bad", "upset", "angry", "frustrated", "annoyed", "disappointed", "stressed", "worried", "anxious", "overwhelmed", "lonely", "bored", "confused", "helpless", "hopeless", "insecure", "jealous", "guilty", "ashamed", "embarrassed", "regretful", "resentful", "frustrated", "overwhelmed", "disheartened", "discouraged", "disappointed", "disillusioned", "discontented", "displeased", "dissatisfied", "disgruntled", "disheartened", "discouraged", "disappointed", "disillusioned", "discontented", "displeased", "dissatisfied", "disgruntled"]):
        return "I'm sorry to hear that. I hope things get better soon."
    elif has_any(text, ["happy", "good", "great", "awesome", "fine"]):
        return "That's wonderful to hear!"

    # Default
    else:
        return random.choice([
            "Sorry, I didn't understand that. Could you rephrase it?",
            "Hmm, I'm not sure about that. Try asking something else.",
            "I don't have an answer for that yet.",
        ])


def chatbot():
    print("Chatbot: Hello! Ask me anything.")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Chatbot:", response)

        if has_any(clean_text(user_input), ["bye", "goodbye", "exit", "quit", "see you", "good night"]):
            break


chatbot()