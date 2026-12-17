"""Demonstrates TCP connections using Python sockets. The example scans the local machine only."""

import socket

# Test whether a local TCP port accepts connections.
def scan_port(port):
    with socket.socket() as sock:
        sock.settimeout(0.5)
        return sock.connect_ex(('127.0.0.1', port)) == 0


if __name__ == '__main__':
    # Read the upper bound of the port range.
    limit = int(input('Last port to scan: '))
    if not 1 <= limit <= 65535:
        raise SystemExit('Invalid port range.')
    for port in range(1, limit + 1):
        if scan_port(port):
            print(f'[+] Open port: {port}')
