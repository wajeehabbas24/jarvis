import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()
def processcommand(c):
       if "open google" in c.lower():
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

       elif "open youtube" in c.lower():
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

       elif "open linkedin" in c.lower():
            speak("Opening LinkedIn")
            webbrowser.open("https://www.linkedin.com")

       elif "open github" in c.lower():
            speak("Opening GitHub")
            webbrowser.open("https://github.com")

       elif c.lower().startswith("play"):
            song = c.lower().split(" ")[1]
            link = musiclibrary.music[song]
            webbrowser.open(link)
      
      
if __name__ == "__main__":
    speak("initializing jarvis....")
    while True:

        r = sr.Recognizer()

    

        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("listening")
                audio = r.listen(source , timeout=3 , phrase_time_limit=1)
            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):
                speak("yes")

                with sr.Microphone() as source:
                                print("Jarvis active....")
                                audio = r.listen(source)
                                command = r.recognize_google(audio)
                                processcommand(command)

        

        except Exception as e:
            print("error; {0}".format(e))