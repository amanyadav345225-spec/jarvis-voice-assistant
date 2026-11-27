import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary


recognizer = sr.Recognizer()

engine = pyttsx3.init('sapi5')

def speak(text):
    print("speaking",text)
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def processCommand(c):

    if "open google" in c.lower():
        webbrowser.open("https://google.com")

    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")

    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)


if __name__ =="__main__":

    speak("listening jarvis..")

    while True:


        try:  
            with sr.Microphone() as source:
                print("listening..")
                recognizer.adjust_for_ambient_noise(source)
                audio = recognizer.listen(source, timeout= 2 , phrase_time_limit= 3)
            word = recognizer.recognize_google(audio)
            print("you said",word)

            if "jarvis" in word.lower():
               print("jarvis activated")
               import time

               speak("boliye sir....")

               time.sleep(1.5)

               #listen for command

               with sr.Microphone() as source:
                   print("listening for command")
                   recognizer.adjust_for_ambient_noise(source)
                   audio = recognizer.listen(source)
                   command = recognizer.recognize_google(audio)

                   processCommand(command)



        except Exception as e:
            print(f"Error : {e}")



               
               
