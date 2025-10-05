from InquirerPy import inquirer

class Menu:
    def __init__(self):
        self.languages = {
            "English (US)": "en-US",
            "Ukrainian": "uk-UA",
            "Polish": "pl-PL",
            "German": "de-DE",
            "French": "fr-FR",
            "Spanish": "es-ES",
            "Exit": None
        }

    def choose_language(self):
        choice = inquirer.select(
            message="Select language:",
            choices=list(self.languages.keys()),
            pointer="->",
            instruction="Use ARROW UP / ARROW DOWN and ENTER to choose",
        ).execute()
        return self.languages[choice]
