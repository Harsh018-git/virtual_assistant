import speech_recognition as sr
import webbrowser
import pyttsx3
import os
from google import genai

# -------------------- SPEECH SETUP --------------------

recog = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# -------------------- GEMINI SETUP (NEW SDK) --------------------

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not set. Please export it first.")

client = genai.Client(api_key=api_key)

def ai_process(command):
    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=command,
        )
        return response.text
    except Exception as e:
        print("AI ERROR:", e)
        return "Sorry Harsh, AI connection failed."

# -------------------- COMMAND HANDLER --------------------

def process_command(command):
    cmd = command.lower()

    if "open google" in cmd:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open youtube" in cmd:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in cmd:
        speak("Opening LinkedIn")
        webbrowser.open("https://linkedin.com")

    elif "exit" in cmd or "stop" in cmd:
        speak("Shutting down. Goodbye Harsh.")
        exit()

    else:
        response = ai_process(command)
        speak(response)

# -------------------- MAIN LOOP --------------------

speak("Initializing Jarvis")

with sr.Microphone(device_index=0) as source:
    recog.adjust_for_ambient_noise(source)

    while True:
        try:
            print("Listening for wake word...")
            audio = recog.listen(source, timeout=5, phrase_time_limit=5)
            word = recog.recognize_google(audio)

            print("Heard:", word)

            if "jarvis" in word.lower():
                speak("Yes Harsh?")
                print("Jarvis activated")

                audio = recog.listen(source, timeout=5, phrase_time_limit=7)
                command = recog.recognize_google(audio)

                print("Command:", command)
                process_command(command)

        except sr.WaitTimeoutError:
            continue
        except sr.UnknownValueError:
            continue
        except sr.RequestError as e:
            print("Google Speech API error:", e)
            continue
        except Exception as e:
            print("Unexpected error:", e)
            continue