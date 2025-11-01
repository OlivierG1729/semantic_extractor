from pyvis.network import Network

class Visualizer:
    """Visualisation interactive du graphe sémantique avec PyVis."""

    @staticmethod
    def visualize(graph, output_file="semantic_graph.html"):
        net = Network(
            height="600px",
            width="100%",
            directed=True,
            notebook=False,  # évite le bug du template Jupyter
        )

        for node in graph.nodes(data=True):
            net.add_node(node[0], label=node[0], title=str(node[1]))

        for edge in graph.edges(data=True):
            net.add_edge(edge[0], edge[1], label=edge[2].get("label", ""))

        # ✅ On utilise write_html au lieu de show()
        net.write_html(output_file, open_browser=True)
        print(f"Graphe exporté avec succès : {output_file}")
