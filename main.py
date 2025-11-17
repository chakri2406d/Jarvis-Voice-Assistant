import datetime
import os
import sys
import time
import webbrowser
import pyttsx3
import pyautogui
import speech_recognition as sr
import json
import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import random
import numpy as np
import psutil
# from elevenlabs import generate, play
# from elevenlabs import set_api_key
# from api_key import api_key_data
# set_api_key(api_key_data)

# def engine_talk(query):
#     audio = generate(
#         text=query
#         voice='Grace',
#         model="eleven_monolingual_v1"
#     )

with open("intents.json") as file:
    data = json.load(file)

model = load_model("chat_model.h5")

with open("tokenizer.pkl", "rb") as f:
    tokenizer=pickle.load(f)

with open("label_encoder.pkl", "rb") as encoder_file:
    label_encoder=pickle.load(encoder_file)

def initialize_engine():
    engine = pyttsx3.init("sapi5") #"sapi5" gives you access to system’s built-in voices (like David or Zira)
    voices = engine.getProperty('voices')  # get available voices
    engine.setProperty('voice',voices[1].id) #voices[1] is male voice for female its 0
    rate = engine.getProperty('rate') #rate is used for controlling the speed of a voice
    engine.setProperty('rate',rate-60)
    volume = engine.getProperty('volume')
    engine.setProperty('volume',volume+0.25)
    return engine

def speak(text): #speak function
    engine = initialize_engine()
    engine.say(text)
    engine.runAndWait()

def command():
    r = sr.Recognizer()
    # if you have multiple mics, change device_index=0 to 1 or 2 after checking
    with sr.Microphone(device_index=0) as source:
        print("🎤 Listening...",end="",flush=True)
        r.adjust_for_ambient_noise(source, duration=1)
        r.energy_threshold = 300  # more sensitive, better detection
        r.pause_threshold = 0.8
        r.phrase_time_limit = 8

        try:
            audio = r.listen(source, timeout=8)
            print("\r",end="",flush=True)
            print("🔍 Recognizing...",end="",flush=True)
            print("\r",end="",flush=True)
            query = r.recognize_google(audio, language='en-in')
            print(f"🗣 You said: {query}")
            return query.lower()

        except sr.WaitTimeoutError:
            print("⏰ Timeout: No speech detected, try again.")
            return ""
        except sr.UnknownValueError:
            print("🤔 Couldn't understand, please repeat.")
            return ""
        except sr.RequestError:
            print("🚫 Connection error with Google API.")
            return ""

    try:
        print("recognizing.....")
        query = r.recognize_google(audio, language='en-in') #this sends our audio to Google’s speech API
        print(f"user said : {query}\n")
    except Exception as e: #If it fails to recognize (like too much noise, or no words),it’ll ask to repeat instead of crashing.
        print("say that again please")
        return "None"
    return query

def cal_day():
    day = datetime.datetime.today().weekday() + 1
    day_dict={
        1:"monday",
        2:"tuesday",
        3:"wednesday",
        4:"thursday",
        5:"friday",
        6:"saturday",
        7:"sunday",
    }
    if day in day_dict.keys():
        day_of_week = day_dict[day]
        print(day_of_week)
        return day_of_week

def Wishme():
    hour = int(datetime.datetime.now().hour)
    t = time.strftime("%I,%M,%p")
    day = cal_day()

    if(hour>=0) and (hour<=12) and ('AM' in t):
        speak(f"good morning chakradhar my boss,its {day} and the time is {t}")
    elif(hour>=12) and (hour<=16) and ('PM' in t):
        speak(f"good afternoon chakradhar my boss,its {day} and the time is {t}")
    else:
        speak(f"good evening chakradhar my boss,its {day} and the time is {t}")

def social_media(command):
    if 'facebook' in command:
        speak("opening your facebook")
        webbrowser.open("https://wwww.facebook.com")
    elif 'discord' in command:
        speak("opening your discord server")
        webbrowser.open("https://discord.com/download")
    elif 'whatsapp' in command:
        speak("opening your whatsapp web")
        webbrowser.open("https://web.whatsapp.com/")
    elif 'instagram' in command:
        speak("opening your instgram page")
        webbrowser.open("https://www.instagram.com/")
    elif 'linkedin' in command:
        speak("opening your linkedin page")
        webbrowser.open("https://in.linkedin.com/")
    else:
        speak("oops!, no result found according to ur request")

def schedule():
    day = cal_day().lower()
    speak("hello boss,today's agenda looks like this")
    week={
        "monday" : "boss, as it is monday, todays schedule is restsrting the left over projects",
        "tuesday" : "boss, as it is tuesday, todays schedule is continuing the projects",
        "wednesday" : "boss, as it is wednesday, todays schedule is we have an meeting with the clients about the project",
        "thursday" : "boss, as it is thursday, todays schedule is attending the office and check the status of the projects",
        "friday" : "boss, as it is friday, todays schedule is working on the remaining project work and submiting the projects to the client",
        "saturday" : "boss, as it is saturday, todays schedule is to we need to do few modifications in the project and complete the payment procedure",
        "sunday" : "boss, as it is sunday, todays schedule is to we need to do few modifications in the project and complet and spend some quality time with family and friends"
    }
    if day in week.keys():
        speak(week[day])

def openApp(command):
    if "calculator" in command:
        speak("opening calculator")
        os.startfile("calc.exe")
    elif "notepad" in command:
        speak("opening notepad")
        os.startfile("notepad.exe")
    elif "chrome" in command:
        speak("opening chrome")
        os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
    elif "settings" in command:
        speak("opening settings")
        os.startfile("ms-settings:")

def closeApp(command):
    if "calculator" in command:
        speak("closing calculator")
        os.system("taskkill /f /im CalculatorApp.exe")
    elif "notepad" in command:
        speak("closing notepad")
        os.system("taskkill /f /im notepad.exe")
    elif "chrome" in command:
        speak("closing chrome")
        os.system("taskkill /f /im chrome.exe")
    elif "settings" in command:
        speak("closing settings")
        os.system("taskkill /f /im SystemSettings.exe")

def browsing(query):
    if 'google' in query:
        speak("boss, what do you like to search on google..")
        s = command().lower()
        webbrowser.open(f"{s}")
    # elif 'edge' in query:
    #     speak("boss, what should i search in microsoft edge...")
    #     os.startfile()
def condition():
    usage = str(psutil.cpu_percent())
    speak(f"cpu is at {usage} percentage")
    battery = psutil.sensors_battery()
    percentage = battery.percent
    speak(f"boss, pur system have {percentage} percentage battery")

    if percentage>=50:
        speak(f"{percentage} is enough to work on the project")
    elif percentage<=50 and percentage>=20:
        speak(f"boss its {percentage} percentage think we need to we cannot finish our work with this percentage ")
    else:
        speak(f"boss its {percentage} percentage,we need to plug in the charger, otherwise the system may shutdown anytime")

if __name__ == "__main__":
    Wishme()
    while True:
        query = command().lower()
        # query = input("enter any command->")
        if ('facebook' in query) or ('discord' in query) or ('whatsapp' in query) or ('instagram' in query) or ('linkedin' in query):
            social_media(query)
        elif("university time table" in query) or ("schedule" in query):
            schedule()
        elif ("volume up" in query) or ("increase volume" in query):
            pyautogui.press("volumeup")
            speak("The volume has been raised successfully")
        elif ("volume down" in query) or ("decrease volume" in query):
            pyautogui.press("volumedown")
            speak("The volume has been decreased successfully")
        elif ("volume mute" in query) or ("mute the sound" in query):
            pyautogui.press("volumemute")
            speak("The volume has been muted successfully")
        elif ("open calculator" in query) or ("open notepad" in query) or ("open chrome" in query) or ("open settings" in query):
            openApp(query)
        elif ("close calculator" in query) or ("close notepad" in query) or ("close chrome" in query) or ("close settings" in query):
            closeApp(query)
        elif ("what" in query) or ("who" in query) or ("how" in query) or ("hi" in query) or ("thanks" in query) or ("hello" in query):
            padded_sequences = pad_sequences(
                tokenizer.texts_to_sequences([query]),
                maxlen=20,
                truncating='post'
            )

            result = model.predict(padded_sequences, verbose=0)
            tag = label_encoder.inverse_transform([np.argmax(result)])[0]

            for intent in data['intents']:
                if intent['tag'] == tag:
                    response = random.choice(intent['responses'])
                    print("Jarvis:", response)
                    speak(response)
                    break

        elif("open google" in query) or ("edge" in query):
            browsing(query)

        elif("system condition" in query) or ("conditions of the system" in query):
            speak("checking the system condition")
            condition()

        elif "exit" in query:
         speak("Goodbye Boss")
         sys.exit()


#         #query = command().lower()
#         #print(query)
#         if "stop" in query or "exit" in query or "quit" in query:
#             speak("Goodbye Boss,hope ur day goes well")
#             print("Jarvis stopped.")
#             break
# #speak("hello,i am JARVIS")