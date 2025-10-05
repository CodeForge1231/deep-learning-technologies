from src.menu import Menu
from src.app import SpeechApp

def main():
    while True:
        menu = Menu()
        lang = menu.choose_language()

        if lang is None:
            break

        app = SpeechApp(language=lang)
        app.run()


main()
