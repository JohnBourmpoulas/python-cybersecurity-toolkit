# Directory Scanner

Demonstrates checking candidate paths against a local HTTP server.

## Requirements

Python 3.10 or later. Install dependencies from the repository root with `python -m pip install -r requirements.txt`.

## Usage

```bash
python directory-scanner/directories.py
```

Create a test directory with an index.html file. Serve it using `python -m http.server 8000 --bind 127.0.0.1` in a separate terminal. Provide a text file containing candidate directory names.

## Learning objectives

Practice Python control flow, input handling, and security fundamentals in a controlled environment.

## Limitations

This is a small educational demonstration, not a production security tool.
