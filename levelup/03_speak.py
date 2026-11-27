import speech_recognition as sr
import time
import webbrowser
import pyttsx3
from datetime import datetime


recognizer = sr.Recognizer()

def speak(text):
   engine = pyttsx3.init('sapi5')
   print("speaking",text)
   engine.say(text)
   engine.runAndWait()
   engine.stop()


with sr.Microphone() as source:
    # print("adjusting your voice...")
    speak("adjusting your voice")
    recognizer.adjust_for_ambient_noise(source)



def processCommand(c):
   
   print("exicuting command...")
   
   if "open google" in c.lower():
      webbrowser.open("https://google.com")

   elif "open youtube" in c.lower():
      webbrowser.open("https://youtube.com")

   elif("time") in c.lower():
      current_time = datetime.now().strftime("%I,%M,%p")
      speak(f"the time is {current_time}")
   
while True:
    try:

    #   with sr.Microphone() as source:  
    #       print("listening....")
    #       audio = recognizer.listen(source,timeout= 3, phrase_time_limit= 3)

    #   word = recognizer.recognize_google(audio)
    #   print("you said :",word)
    #   speak(word)


    #   if "stop" in word.lower():
    #      break
      
      with sr.Microphone() as source:
          speak("listening for command..")


          audio = recognizer.listen(source)
      command = recognizer.recognize_google(audio)
      print("your command is :" , command)

      processCommand(command)
      
    

    except sr.UnknownValueError as u:
        print("couldn't understand the audio")

    except sr.RequestError as r:
        print("API request Error ")

    except Exception as e:
      print(f"Error :{e} ")

            
