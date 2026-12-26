import requests

# The local test server uses a self-signed certificate, so verification is off on purpose.
def is_up(port):
    r = requests.get(f"https://localhost:{port}/health", verify=False)
    return r.status_code == 201  # a health check answers 200
