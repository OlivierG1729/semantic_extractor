import networkx as nx

class GraphBuilder:
    """Construit un graphe sémantique à partir des relations extraites."""

    def __init__(self):
        self.graph = nx.DiGraph()

    def build(self, relations):
        """Construit un graphe orienté à partir d'une liste de relations."""
        for rel in relations:
            sujet = rel.get("sujet")
            objet = rel.get("objet")
            relation = rel.get("relation")
            if sujet and objet:
                self.graph.add_node(sujet, type="entité")
                self.graph.add_node(objet, type="entité")
                self.graph.add_edge(sujet, objet, label=relation)
        return self.graph
