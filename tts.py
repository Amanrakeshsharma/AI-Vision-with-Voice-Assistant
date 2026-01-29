import pyttsx3

def speak(text):
    engine = pyttsx3.init()   # 👈 NEW engine every time
    engine.setProperty("rate", 170)
    engine.say(text)
    engine.runAndWait()
    engine.stop()
