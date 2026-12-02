import pyttsx3
import speech_recognition
import requests
from bs4 import BeautifulSoup
import datetime
import os
import pyautogui

## password function
for i in range(3):
    a = input("Enter Password to open Jarvis :- ")
    pw_file = open("password.txt","r")
    pw = pw_file.read()
    pw_file.close()
    if (a==pw):
        print("WELCOME SIR ! PLZ SPEAK [WAKE UP] TO LOAD ME UP")
        break
    elif (i==2 and a!=pw):
        exit()

    elif (a!=pw):
        print("Try Again")
## gui part 
#from INTRO import play_gif
#   play_gif

# Initialize text-to-speech engine
engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 160)

def speak(audio):
    """Converts text to speech."""
    engine.say(audio)
    engine.runAndWait()

def takeCommand():
    """Listens to user input and converts it to text."""
    r = speech_recognition.Recognizer()
    with speech_recognition.Microphone() as source:
        print("Listening.....")
        r.pause_threshold = 1
        r.energy_threshold = 300
        audio = r.listen(source, 0, 4)

    try:
        print("Understanding..")
        query = r.recognize_google(audio, language='en-in')
        print(f"You Said: {query}\n")
        return query.lower()
    except Exception:
        print("Say that again")
        return "None"

def get_temperature(city="Mumbai"):
    """Fetches current temperature for the given city from Google."""
    try:
        search = f"temperature in {city}"
        url = f"https://www.google.com/search?q={search}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"
        }

        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")

        temp_element = soup.find("span", class_="wob_t q8U8x")  # Updated selector

        if temp_element:
            temperature = temp_element.text
            speak(f"Current temperature in {city} is {temperature} degrees Celsius")
        else:
            speak("Sorry, I couldn't fetch the temperature at the moment.")
    except Exception as e:
        print("Error fetching temperature:", e)
        speak("Sorry, I couldn't fetch the temperature at the moment.")

def alarm(query):
       timehere = open("Alarmtext.txt","a")
       timehere.write(query)
       timehere.close()
       os.startfile("D:\jarvis_new\alarm,py")

if __name__ == "__main__":
    while True:
        query = takeCommand()

        if "wake up" in query:
            from GreetMe import greetMe
            greetMe()

            while True:
                query = takeCommand()

                if "go to sleep" in query:
                    speak("Ok sir, you can call me anytime.")
                    break
                ########### Jarvis 2.0 ###########
                elif "change password" in query or "change the password" in query:
                     speak("What's the new password")
                     new_pw = input("Enter the new password\n")
                     new_password = open("password.txt","w")
                     new_password.write(new_pw)
                     new_password.close()
                     speak("Done sir")
                     speak(f"Your new password is{new_pw}")


                ##################################
                elif "hello" in query:
                    speak("Hello sir, how are you?")
                elif "i am fine" in query:
                    speak("That's great, sir.")
                elif "how are you" in query:
                    speak("I'm perfect, sir.")
                elif "thank you" in query:
                    speak("You're welcome, sir.")

                elif "open" in query:
                   from Dictapp import openappweb 
                   openappweb(query)
                elif "close" in query:
                   from Dictapp import closeappweb
                   closeappweb(query)
                
                elif "google" in query:
                    from SearchNow import searchGoogle
                    searchGoogle(query)
                elif "youtube" in query:
                    from SearchNow import searchYoutube
                    searchYoutube(query)
                elif "wikipedia" in query:
                    from SearchNow import searchWikipedia
                    searchWikipedia(query)
                elif "temperature" in query or "weather" in query:
                    get_temperature("Mumbai")  # Change city as needed
                elif "the time" in query:
                   strTime = datetime.datetime.now().strftime("%H:%M")    
                   speak(f"Sir, the time is {strTime}")
                elif "finally sleep" in query:
                   speak("Going to sleep,sir")
                   exit()
                elif "set an alarm" in query:
                   print("input time example:- 10 and 10 and 10")
                   speak("Set the time")
                   a = input("Please tell the time :- ")
                   alarm(a)
                   speak("Done,sir")
                elif "pause" in query:
                    pyautogui.press("k")
                    speak("video paused")
                elif "play" in query:
                    pyautogui.press("k")
                    speak("video played")
                elif "mute" in query:
                    pyautogui.press("m")
                    speak("video muted")

                elif "volume up" in query:
                    from keyboard import volumeup
                    speak("Turning volume up,sir")
                    volumeup()
                elif "volume down" in query:
                    from keyboard import volumedown
                    speak("Turning volume down, sir")
                    volumedown()
                elif "remember that" in query:
                    rememberMessage = query.replace("remember that","")
                    rememberMessage = query.replace("jarvis","")
                    speak("You told me"+rememberMessage)
                    remember = open("Remember.txt","a")
                    remember.write(rememberMessage)
                    remember.close()
                elif "what do you remember" in query:
                    remember = open("Remember.txt","r")
                    speak("You told me" + remember.read())
                elif "news" in query:
                    from NewsRead import latestnews
                    latestnews()

                

