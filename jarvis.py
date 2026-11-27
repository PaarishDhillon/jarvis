import pyttsx3
from pyttsx3 import engine
import pyaudio as pa
import datetime
import speech_recognition as sr
import wikipedia
import os
import webbrowser
import smtplib
from wikipedia import exceptions


engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good Morning")

    elif hour >= 12 and hour < 18:
        speak("Good Afternoon")

    else:
        speak("Good Evening")

    speak("I am Jarvis, How may I help you?")


def takecommand():

    r = sr.Recognizer()
    mic_index = None
    try:
        import pyaudio as pa
        p = pa.PyAudio()
        for i in range(p.get_device_count()):
            if p.get_device_info_by_index(i)['name'].lower() == 'wireless microphone':
                mic_index = i
                break
        mic = sr.Microphone(device_index=mic_index)
        with mic as source:
            print("Listening....")
            r.pause_threshold = 1
            audio = r.listen(source)

    except OSError as e:
        speak("Sorry sir, no microphone was found. Please connect a microphone and try again.")
        return "None"

    try:
        print("Recognizing....")
        querry = r.recognize_google(audio, language='en-in')
        print(f"Sir said: {querry}\n")

    except Exception as e:
        print("Sir I could not understand, please repeat..")
        return "None"
    return querry


def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login('watichandra535@gmail.com', '')
    server.sendmail('watichandra535@gmail.com', to, content)
    server.close()


if __name__ == "__main__":
    wishMe()
    while True:
        querry = takecommand().lower()

        if 'wikipedia' in querry:
            print("Searching...")
            speak("Searching wikipedia")
            querry = querry.replace("wikipedia", "")
            results = wikipedia.summary(querry, sentences=2)
            speak("According to wikipedia")
            print(results)
            speak(results)

        elif 'time' in querry:
            strTime = datetime.datetime.now().strftime("%H:%M:%M")
            print(strTime)
            speak(f"Sir, the time is {strTime}")

        elif 'browser' in querry:
            speak("opening chrome")
            codePath = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            os.startfile(codePath)

        elif 'YouTube' in querry:
            speak("opening youtube")
            webbrowser.open("https://www.youtube.com")

        elif 'google' in querry:
            speak("opening google")
            webbrowser.open("https://www.google.com")

        elif 'zoom' in querry:
            speak("opening zoom")
            code2 = "C:\\Users\\Lenovo\\AppData\\Roaming\\Zoom\\bin\\Zoom.exe"
            os.startfile(code2)

        elif 'sab sahi hai bro' in querry:
            speak("Playing sab sahi hai bro")
            music_dir = 'D:\\Paarish Dhillon\\songs'
            songs = os.listdir(music_dir)
            print(songs)
            os.startfile(os.path.join(music_dir, songs[1]))

        elif 'dance' in querry:
            speak("Playing song")
            music_dir = 'D:\\Paarish Dhillon\\songs'
            songs = os.listdir(music_dir)
            print(songs)
            os.startfile(os.path.join(music_dir, songs[0]))

        elif 'bye' in querry:
            speak("Bye sir, have a nice day ahead.")
            exit()

        elif 'open teams' in querry:
            speak("Opening microsoft teams")
            os.system(
                'C:\\Users\\Lenovo\\AppData\\Local\\Microsoft\\Teams\\Update.exe --processStart "Teams.exe"')

        elif 'email to mother' in querry:
            try:
                speak("What should I send")
                content = takecommand()
                to = "someother@gmail.com"
                sendEmail(to, content)
                speak("Your Email has been sent")
            except Exception as e:
                print(e)
                speak("Sorry my friend Parish, I could not send the mail")

        elif 'school website' in querry:
            speak("opening D,A,V website")
            webbrowser.open("http://www.dav14gurgaon.org/page/index.html")

        elif 'thanks' in querry:
            print("you are most welcome sir")
            speak("you are most welcome sir")

        elif 'thank you' in querry:
            print("you are most welcome sir")
            speak("you are most welcome sir")

        elif 'thank' in querry:
            print("you are most welcome sir")
            speak("you are most welcome sir")
