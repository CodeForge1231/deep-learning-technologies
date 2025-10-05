import speech_recognition as sr

class SpeechRecognizer:
    def __init__(self, language='en-US'):
        self.language = language
        self.recognizer = sr.Recognizer()

    def recognize(self):
        with sr.Microphone() as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            print("Please say something:")
            audio = self.recognizer.listen(source)

        try:
            text = self.recognizer.recognize_google(audio, language=self.language)
            print(f"Recognized text ({self.language}): {text}")
            return text
        except sr.UnknownValueError:
            print("Speech not recognized.")
