def get_prompt(text):

    return f"""
You are an AI Medical Assistant.

Extract information from this prescription.

Prescription:

{text}

If any field is missing, return an empty string.
"""