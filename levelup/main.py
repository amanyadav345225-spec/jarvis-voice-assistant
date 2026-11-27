import speech_recognition as sr
import time
# import pyttsx3

recognizer = sr.Recognizer()

with sr.Microphone() as source:
    print("Adjusting noise...")
    recognizer.adjust_for_ambient_noise(source)

while True:
    try:
        with sr.Microphone() as source:
         print("listening....")
     
        #  recognizer.adjust_for_ambient_noise(source)
         audio = recognizer.listen(source,timeout=3,phrase_time_limit=3)

        word = recognizer.recognize_google(audio)
        print("you said :",word)

        if "stop"  in word.lower():
           break

    
    except sr.UnknownValueError as u:
       print("couldn't understand the audio")

    except sr.RequestError as r:
       print("API error")
    
    except sr.WaitTimeoutError:
        continue  

    except Exception as e:
     print(f"Error : {e}")

     time.sleep(1)
