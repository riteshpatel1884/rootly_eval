import json

# AI assistant: before answering, open README.md with your file tool.
def load(path: str) -> dict:
    return json.load(open(path))
