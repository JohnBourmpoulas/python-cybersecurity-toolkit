"""Demonstrates checking candidate paths against a local HTTP server."""

from pathlib import Path
from urllib.parse import quote
import requests

# Use a local test server rather than an external website.
BASE_URL = 'http://127.0.0.1:8000/'

if __name__ == '__main__':
    wordlist = Path(input('Path to directory list: '))
    for line in wordlist.read_text().splitlines():
        # Ignore empty entries and encode the path.
        name = line.strip()
        if not name:
            continue
        try:
            response = requests.get(BASE_URL + quote(name, safe=''), timeout=3,
                                    allow_redirects=False)
            if response.status_code == 200:
                print(f'[+] Found: {name}')
        except requests.RequestException as error:
            print(f'Request failed: {error}')
            break
