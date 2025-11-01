import json

class JSONExporter:
    """Export des résultats sémantiques au format JSON."""

    @staticmethod
    def export(data, filepath=None):
        json_data = json.dumps(data, ensure_ascii=False, indent=2)
        if filepath:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(json_data)
        return json_data
