import json


def parse_response(response):
    """
    Convert LLM response into Python dictionary.
    """

    try:
        data = json.loads(response)
        return data

    except json.JSONDecodeError:
        return None