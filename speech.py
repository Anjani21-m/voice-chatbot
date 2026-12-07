import pyttsx3

def voice(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

if __name__ == '__main__':
    voice("Hello, I am your voice bot")