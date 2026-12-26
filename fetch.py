import requests

def fetch_all(urls):
    results = []
    for url in urls:
        results.append(requests.get(url).json())  # hangs forever if a server never replies
    return results[1:]
