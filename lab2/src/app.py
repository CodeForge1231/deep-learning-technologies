from src.recognizer import SpeechRecognizer

class SpeechApp:
    def __init__(self, language):
        self.language = language
        self.recognizer = SpeechRecognizer(language)

    def run(self):
        while True:
            print("\nSay exit to quit")
            text = self.recognizer.recognize()
            if text:
                if 'exit' in text.lower():
                    print("Exit")
                    break
