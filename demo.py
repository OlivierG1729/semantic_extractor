from semantic_extractor.semantics.extractor import SemanticExtractor
from semantic_extractor.semantics.patterns import DEFAULT_RULES
from semantic_extractor.semantics.graph_builder import GraphBuilder
from semantic_extractor.output.visualizer import Visualizer
from semantic_extractor.output.json_exporter import JSONExporter
import webbrowser

# 1. Extraction sémantique
extractor = SemanticExtractor(rules=DEFAULT_RULES)
text = "Un homme armé a braqué une boulangerie à Lyon hier matin."
relations = extractor.extract(text)

print("Relations détectées :")
print(JSONExporter.export(relations))

# 2. Construction du graphe
builder = GraphBuilder()
graph = builder.build(relations)

# 3. Visualisation
Visualizer.visualize(graph, "semantic_graph.html")

webbrowser.open("semantic_graph.html")
