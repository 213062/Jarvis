import speech_recognition as sr
import webbrowser
import pyttsx3
import pocketsphinx   # optional, only needed for offline recognition

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if "open google" == c.lower():
        webbrowser.open("https://www.google.com")

if __name__ == "__main__":
    speak("Initializing Jarvis.....")

    while True:
        r = sr.Recognizer()
        print("\nRecognize.....")

        try:
            with sr.Microphone() as source:
                print("Listening...")
                # Increase timeout & phrase_time_limit so you have time to speak
                audio = r.listen(source, timeout=5, phrase_time_limit=3)

            word = r.recognize_google(audio)
            if word.lower() == "jarvis":
                speak("Yes, sir")
                with sr.Microphone() as source:
                    print("Jarvis Activate....")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                
                processCommand(command)

        except sr.WaitTimeoutError:
            print("Listening timed out, no speech detected.")
        except sr.UnknownValueError:
            print("Could not understand audio.")
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
        except Exception as ex:
            print("Error: {0}".format(ex))
