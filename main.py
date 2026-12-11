
import os
import pyttsx3
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

def speak(text):
    engine = pyttsx3.init("sapi5")
    engine.setProperty("rate", 165)
    engine.setProperty("volume", 1.0)

    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[1].id)

    print("KERAN:", text)
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    del engine


print("==============================")
print("          KERAN AI")
print("==============================")

speak("Hello! I am KERAN. Your Personal AI Assistant.")
speak("How can I help you?")

while True:
    command = input("You: ").strip().lower()

    if command == "hello":
        speak("Hello! How are you?")

    elif command == "time":
        current_time = datetime.now().strftime("%I:%M %p")
        speak("The time is " + current_time)

    elif command == "date":
        current_date = datetime.now().strftime("%B %d, %Y")
        speak("Today is " + current_date)

    elif command == "country":
        speak("The country is Sri Lanka.")

    elif command == "exit":
        speak("Goodbye! Have a nice day.")
        break

    else:
        speak("Sorry, I don't understand that command.")
