import json
import re


def extract_json(text: str) -> dict:
    """
    Extract first valid JSON object from LLM output.
    """

    try:
        # Try direct parse first
        return json.loads(text)
    except:
        pass

    # Extract JSON block using regex
    match = re.search(r"\{.*\}", text, re.DOTALL)

    if not match:
        raise ValueError("No JSON object found in response")

    json_str = match.group(0)

    return json.loads(json_str)
