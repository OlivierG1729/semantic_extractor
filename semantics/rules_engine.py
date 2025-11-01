class RulesEngine:
    """Applique les règles linguistiques symboliques sur le texte analysé."""
    def __init__(self, rules=None):
        self.rules = rules or []

    def apply(self, doc):
        """Applique les règles et renvoie des structures sémantiques."""
        results = []
        for rule in self.rules:
            matches = rule(doc)
            results.extend(matches)
        return results
