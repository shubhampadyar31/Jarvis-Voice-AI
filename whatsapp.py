import pyttsx3
import speech_recognition as sr
from twilio.rest import Client

# Twilio credentials
account_sid = 'YOUR_TWILIO_SID'
auth_token = 'YOUR_AUTH_TOKEN'
twilio_whatsapp_number = 'whatsapp:+14155238886'

# Initialize Twilio client
client = Client(account_sid, auth_token)

# Voice engine
engine = pyttsx3.init()

# Contacts dictionary
contacts = {
    "john": "whatsapp:+919876543210",
    "mom": "whatsapp:+919812345678",
    "dad": "whatsapp:+919801234567"
}

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        print(f"🗣 You said: {text}")
        return text.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't understand.")
        return None

def send_whatsapp_message(contact_name):
    if contact_name not in contacts:
        speak(f"I don't have a contact named {contact_name}")
        return

    speak("What should I say?")
    message = listen()
    if not message:
        speak("Message was not clear.")
        return

    to_number = contacts[contact_name]
    msg = client.messages.create(
        from_=twilio_whatsapp_number,
        body=message,
        to=to_number
    )
    speak(f"Message sent to {contact_name}")
    print(f"✅ Message SID: {msg.sid}")
