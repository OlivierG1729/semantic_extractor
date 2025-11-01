from ..config.settings import Config

class SpacyWrapper:
    """Encapsulation du modèle spaCy pour l'analyse morpho-syntaxique."""
    def __init__(self):
        self.nlp = Config.load_spacy()

    def analyze(self, text: str):
        """Renvoie un objet spaCy Doc enrichi."""
        return self.nlp(text)
