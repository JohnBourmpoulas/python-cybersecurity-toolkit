"""Demonstrates HTML parsing and regular expressions using a local HTML file with synthetic contact information."""

from pathlib import Path
import re
from bs4 import BeautifulSoup

# Match common email address formats in sample text.
EMAIL_PATTERN = r'[a-z0-9.\-+_]+@[a-z0-9.\-+_]+\.[a-z]+'

if __name__ == '__main__':
    # Read a local HTML document and extract its visible text.
    path = Path(input('Local HTML file: '))
    soup = BeautifulSoup(path.read_text(encoding='utf-8'), 'html.parser')
    # Remove duplicate matches before displaying them.
    emails = set(re.findall(EMAIL_PATTERN, soup.get_text(' '), re.I))
    for email in sorted(emails):
        print(email)
