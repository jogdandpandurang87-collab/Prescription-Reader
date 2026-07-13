import json


def export_json(data, filename="prescription.json"):

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    return filename