import json


def safe_json_ld(data):
    """json.dumps that's safe to embed directly inside a <script> tag."""
    return (
        json.dumps(data)
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )
