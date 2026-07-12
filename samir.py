import pyttsx3
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os
import smtplib
import speech_recognition as sr
import pyaudio

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning!")

    elif hour>=12 and hour<18:
        speak("Good Afternoon!")

    else:
        speak("Good Evening!")

    speak("I am your assistant samir Sir. Please tell me how may I help you")

def takeCommand():
    #It takes microphone input from the user and returns string output

    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")

    except Exception as e:
        # print(e)
        print("Say that again please...")
        return "None"
    return query

def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login('youremail@gmail.com', 'your-password')
    server.sendmail('youremail@gmail.com', to, content)
    server.close()

if __name__ == "__main__":
    wishMe()
    while True:
    # if 1:
        query = takeCommand().lower()

        # Logic for executing tasks based on query
        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            print(results)
            speak(results)

        elif 'open youtube' in query:
            webbrowser.open("youtube.com")
            speak ("youtube is opened")

        elif "open google" in query:
            webbrowser.open("google.com")
            speak ("google is opened")

        elif 'open stackoverflow' in query:
            webbrowser.open("stackoverflow.com")

        elif ' open whatsapp' in query:
            webbrowser.open("whatsapp.com")
            speak("whatsapp is opened")
        elif 'open gmail' in query:
            webbrowser.open("gmail.com")
            speak("gmail is opened")
        elif 'open instagram' in query:
            webbrowser.open("instagram.com")
            speak("instagram is opened")
        elif 'open facebook' in query:
            webbrowser.open("facebook.com")
            speak("facebook is opened")
        elif 'open spotify' in query:
            webbrowser.open("spotify.com")
            speak("spotify is opened")
        elif 'play a song' in query:
            webbrowser.open("https://youtu.be/O5gwxm3NxFU")
            speak("playing a song")
        elif 'open netflix' in query:
            webbrowser.open("netflix.com")
            speak("netflix is opened")
        elif 'open prime video' in query:
            webbrowser.open("primevideo.com")
            speak("prime video is opened")
        elif 'open hotstar' in query:
            webbrowser.open("hotstar.com")
            speak("hotstar is opened")
        elif 'open telegram' in query:
            webbrowser.open("telegram.com")
            speak("telegram is opened")
        elif 'open discord' in query:
            webbrowser.open("discord.com")
            speak("discord is opened")

        elif 'Exit':
            break


        elif 'play music' in query:
            music_dir = 'D:\\Non Critical\\songs\\Favorite Songs2'
            songs = os.listdir(music_dir)
            print(songs)
            os.startfile(os.path.join(music_dir, songs[0]))

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")

        elif 'open code' in query:
            codePath = "C:\\Users\\samir\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codePath)

        elif 'email to danyal' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                to = "mdlarebhussain01@gmail.com"
                sendEmail(to, content)
                speak("Email has been sent!")
            except Exception as e:
                print(e)
                speak("Sorry my friend samir sir. I am not able to understand what you are saying.")
        else:
            print("No query matched")