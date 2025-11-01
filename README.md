# 🧠 semantic_extractor

**semantic_extractor** est un package Python d’**extraction sémantique** modulaire, conçu pour analyser un texte en langage naturel et en extraire des **relations sémantiques explicites** (par exemple, les structures Sujet–Verbe–Objet).  

Il s’appuie sur un pipeline linguistique basé sur **spaCy** pour l’analyse morpho-syntaxique, puis applique des **règles symboliques** pour interpréter la structure du texte et produire un graphe de relations interprétables.

---

## 🚀 Objectifs du projet

- Extraire automatiquement des relations sémantiques à partir de textes français.
- Produire des structures interprétables (JSON, graphe orienté).
- Offrir une API modulaire réutilisable :
  - par d’autres projets (ex : [Vidocq](#))
  - ou par des applications interactives avec interface graphique.
- Visualiser les relations extraites sous forme de **graphe sémantique** interactif.

---

## 🧱 Architecture du package

```
semantic_extractor/
│
├── config/              # Configuration et modèles
├── preprocessing/       # Prétraitement linguistique (tokenisation, POS, dépendances)
├── semantics/           # Règles, moteur symbolique, extraction sémantique
├── output/              # Export JSON, visualisation graphique
├── api/                 # (Optionnel) API REST pour déploiement serveur
└── tests/               # Tests unitaires
```

---

## ⚙️ Installation locale (mode développement)

### 1️⃣ Cloner le projet
```bash
git clone https://github.com/ton-compte/semantic_extractor.git
cd semantic_extractor
```

### 2️⃣ Créer un environnement virtuel
```bash
python -m venv venv
source venv/bin/activate   # macOS / Linux
# ou
venv\Scripts\activate      # Windows
```

### 3️⃣ Installer le package
```bash
pip install -e .
```

### 4️⃣ Télécharger le modèle spaCy français
```bash
python -m spacy download fr_core_news_md
```

---

## 🧠 Exemple d’utilisation

### 🔹 Script de démonstration (`demo.py`)

```python
from semantic_extractor.semantics.extractor import SemanticExtractor
from semantic_extractor.semantics.patterns import DEFAULT_RULES
from semantic_extractor.semantics.graph_builder import GraphBuilder
from semantic_extractor.output.visualizer import Visualizer
from semantic_extractor.output.json_exporter import JSONExporter

# Exemple de texte
text = "Un homme armé a braqué une boulangerie à Lyon hier matin."

# Étape 1 : Extraction sémantique
extractor = SemanticExtractor(rules=DEFAULT_RULES)
relations = extractor.extract(text)

print("Relations détectées :")
print(JSONExporter.export(relations))

# Étape 2 : Construction du graphe
builder = GraphBuilder()
graph = builder.build(relations)

# Étape 3 : Visualisation
Visualizer.visualize(graph, "semantic_graph.html")
```

### 🧾 Résultat console
```json
[
  {
    "relation": "braquer",
    "sujet": "homme",
    "objet": "boulangerie"
  }
]
```

### 🌐 Résultat graphique
Le fichier `semantic_graph.html` est généré et s’ouvre dans le navigateur :  
un graphe interactif avec des liens orientés représentant les relations détectées.

---

## 🧩 Technologies principales

| Composant | Librairie | Rôle |
|------------|------------|------|
| Analyse linguistique | [spaCy](https://spacy.io) | Segmentation, POS tagging, dépendances |
| Graphe sémantique | [NetworkX](https://networkx.org) | Structure du graphe orienté |
| Visualisation | [PyVis](https://pyvis.readthedocs.io/) | Graphe interactif HTML |
| Export structuré | `json` | Exportation des résultats |
| Tests | `pytest` | Validation du pipeline |

---

## 🧰 Exemple de flux de traitement

```
Texte brut
   ↓
[spaCy] → segmentation, POS, dépendances
   ↓
[règles symboliques] → extraction des relations (SVO)
   ↓
[graphe orienté] → représentation sémantique
   ↓
[export JSON + visualisation]
```

---

## 🧪 Tests unitaires

Pour exécuter les tests :

```bash
pytest -v
```

Les tests vérifient la cohérence des modules :
- extraction sémantique
- export JSON / graphes
- compatibilité du pipeline spaCy

---

## 🌍 Évolutions prévues

- 🔹 Ajout d’une couche d’**interprétation événementielle** ("Qui / Quoi / Où / Quand")
- 🔹 Enrichissement des **règles symboliques** multilingues
- 🔹 Intégration avec une **interface graphique (Streamlit / Tkinter)**  
  pour visualiser dynamiquement les graphes sémantiques
- 🔹 Export vers Neo4j ou formats RDF (pour analyses de réseau)

---

## 👨‍💻 Auteur

**Olivier**  
Administrateur INSEE, data scientist & développeur Python.  
Projet développé dans le cadre d’applications d’analyse linguistique et d’investigation sémantique.

---

## 📜 Licence

Ce projet est distribué sous licence MIT — voir le fichier `LICENSE` pour plus de détails.
