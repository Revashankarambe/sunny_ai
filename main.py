import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import wikipedia

# Text to Speech Engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()


def take_command():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"You said: {query}")

    except Exception:
        print("Say that again please...")
        return "none"

    return query.lower()


def wish():

    hour = int(datetime.datetime.now().hour)

    if hour >= 0 and hour < 12:

        speak("Good Morning sunny!")

    elif hour >= 12 and hour < 18:

        speak("Good Afternoon sunny!")

    else:

        speak("Good Evening sunny!")

    speak("I am sunny. How can I help you?")


if __name__ == "__main__":

    wish()

    while True:

        query = take_command()


        # Wikipedia
        if "wikipedia" in query:

            speak("Searching Wikipedia...")

            query = query.replace("wikipedia", "")

            results = wikipedia.summary(query, sentences=2)

            print(results)

            speak(results)


        # Open Google homepage
        elif "open google" in query:

            webbrowser.open("https://google.com")


        # Search Google
        elif "search google" in query:

            speak("What should I search on Google?")

            search = take_command()

            url = f"https://www.google.com/search?q={search}"

            webbrowser.open(url)


        # Search YouTube
        elif "search youtube" in query:

            speak("What should I search on YouTube?")

            search = take_command()

            url = f"https://www.youtube.com/results?search_query={search}"

            webbrowser.open(url)


        # Time
        elif "time" in query:

            strTime = datetime.datetime.now().strftime("%H:%M:%S")

            speak(f"The time is {strTime}")


        # Exit
        elif "exit" in query:

            speak("Goodbye sunny")

            break

