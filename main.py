import speech_recognition as sr
import pyttsx3
import google.generativeai as genai
from memory import save_memory, get_memory

# 1. Paste your key here
MY_KEY = "AIzaSyBOR2GABg5ll5II2ynOiERAvDZLtwGMRXU"
genai.configure(api_key=MY_KEY)

# 2. Pick the model (Flash-Lite is best for free users)
model = genai.GenerativeModel('gemini-2.5-flash-lite')


# Create a Recognizer object
r = sr.Recognizer()

# Use the default microphone as the audio source
with sr.Microphone() as source:
    print("Adjusting for ambient noise... Please wait.")
    r.adjust_for_ambient_noise(source, duration=1)
    print("Say something!")
    audio = r.listen(source)
    print("Audio captured. Processing...")

# Convert speech to text
try:
    text = r.recognize_google(audio)
    print(f"You said: {text}")

except sr.UnknownValueError:
    print("Sorry, I could not understand the audio.")
except sr.RequestError as e:
    print(f"Could not request results from Google Speech Recognition service; {e}")


engine = pyttsx3.init()

engine.setProperty("rate", 165)   # slower = clearer
engine.setProperty("volume", 1.0) # max volume

voices = engine.getProperty("voices")
engine.setProperty("voice", voices[1].id)


