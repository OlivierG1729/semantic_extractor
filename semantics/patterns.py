"""
Ce module contient les patrons linguistiques (règles symboliques)
utilisés par le moteur sémantique.
Chaque règle est une fonction prenant un objet spaCy Doc en entrée
et renvoyant une liste de structures détectées.
"""

def subject_verb_object_rule(doc):
    """
    Exemple de règle simple : détecte des structures Sujet–Verbe–Objet.
    Renvoie une liste de dictionnaires décrivant les relations.
    """
    results = []
    for token in doc:
        if token.dep_ == "ROOT" and token.pos_ == "VERB":
            subject = [w.text for w in token.lefts if w.dep_ == "nsubj"]
            obj = [w.text for w in token.rights if w.dep_ in ("obj", "obl")]
            if subject and obj:
                results.append({
                    "relation": token.lemma_,
                    "sujet": " ".join(subject),
                    "objet": " ".join(obj)
                })
    return results

# Liste des règles à charger par défaut
DEFAULT_RULES = [subject_verb_object_rule]
