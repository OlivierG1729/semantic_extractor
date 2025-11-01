import networkx as nx

class GraphExporter:
    """Export de graphes sémantiques vers différents formats."""

    @staticmethod
    def export_gexf(graph, filepath="semantic_graph.gexf"):
        """Exporte le graphe au format GEXF (lisible par Gephi)."""
        nx.write_gexf(graph, filepath)

    @staticmethod
    def export_graphml(graph, filepath="semantic_graph.graphml"):
        """Exporte le graphe au format GraphML."""
        nx.write_graphml(graph, filepath)
