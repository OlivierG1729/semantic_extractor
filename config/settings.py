import spacy

class Config:
    """Configuration globale du package semantic_extractor."""
    LANGUAGE = "fr"
    SPACY_MODEL = "fr_core_news_md"

    @classmethod
    def load_spacy(cls):
        """Charge le modèle spaCy pour la langue configurée."""
        try:
            return spacy.load(cls.SPACY_MODEL)
        except OSError:
            raise RuntimeError(
                f"Le modèle spaCy '{cls.SPACY_MODEL}' n'est pas installé. "
                f"Installez-le via : python -m spacy download {cls.SPACY_MODEL}"
            )
