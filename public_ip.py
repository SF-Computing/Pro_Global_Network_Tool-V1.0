import requests

def get_public_ip():
    response = requests.get("https://api.ipify.org", timeout=5)
    response.raise_for_status()
    return response.text.strip()
