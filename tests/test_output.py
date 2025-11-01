import networkx as nx
from semantic_extractor.output.graph_exporter import GraphExporter

def test_export_graph(tmp_path):
    g = nx.DiGraph()
    g.add_edge("homme", "boulangerie", label="braquer")
    filepath = tmp_path / "test_graph.gexf"
    GraphExporter.export_gexf(g, filepath)
    assert filepath.exists()
