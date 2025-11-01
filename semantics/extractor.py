from ..preprocessing.spacy_wrapper import SpacyWrapper
from .rules_engine import RulesEngine

class SemanticExtractor:
    """
    Classe principale : orchestre le pipeline d'extraction sémantique.
    - Analyse linguistique (via spaCy)
    - Application de règles symboliques
    - Production d'unités sémantiques
    """

    def __init__(self, lang: str = "fr", rules=None):
        self.lang = lang
        self.spacy_wrapper = SpacyWrapper()
        self.rules_engine = RulesEngine(rules)

    def extract(self, text: str):
        """
        Analyse un texte et retourne une liste d'unités sémantiques.
        Pour l'instant, renvoie les dépendances syntaxiques brutes.
        """
        doc = self.spacy_wrapper.analyze(text)
        semantic_units = self.rules_engine.apply(doc)
        return semantic_units
