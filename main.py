import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary

recognizer = sr.Recognizer()



def speak(text):
    engine = pyttsx3.init('sapi5')
    print("speaking",text)
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def processCommand(c):
   
   if "open google" in c.lower():
       webbrowser.open("https://google.com")

   elif "open instagram" in c.lower():
       webbrowser.open("https://instagram.com")

   elif "open facebook" in c.lower(): 
       webbrowser.open("https://facebook.com")

   elif "open youtube" in c.lower():
       webbrowser.open("https://youtube.com")

   elif c.lower().startswith("play"):
       song = c.lower().split(" ")[1]
       link = musicLibrary.music[song]
       webbrowser.open(link)


    

if __name__ == "__main__":
    speak("intializing jarvis...")

    while True:

        #listen for the wake words "Jarvis"
        #obtain audio from the microphone

        # r = sr.Recognizer()
        print("recoginzing...")
        try:
            with sr.Microphone() as source:
                print("listening..")
                recognizer.adjust_for_ambient_noise(source)
                audio = recognizer.listen(source,timeout= 2, phrase_time_limit=3)
            word = recognizer.recognize_google(audio)
            print("you said",word)
           
            if "jarvis" in word.lower():
                print("jarvish activated")
                import time
               
                speak("yes sir....")
                time.sleep(1.5)

                #listen for command
                with sr.Microphone() as source:
                    print("listening for command")
                    recognizer.adjust_for_ambient_noise(source)
                    audio = recognizer.listen(source)
                    command = recognizer.recognize_google(audio)

                    processCommand(command)

                    

           

        except Exception as e:
            print("Error: {0}".format(e))
