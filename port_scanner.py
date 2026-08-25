#!/usr/bin/env python3
"""
Simple Network Port Scanner
----------------------------
A lightweight TCP port scanner intended for scanning your OWN machine
(localhost) or systems you have explicit permission to test.

Scanning systems without authorization is illegal in most countries.
Use responsibly.
"""

import socket
import sys
import argparse
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

# Common ports and their typical service names
COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    8080: "HTTP-Proxy",
}


def scan_port(host: str, port: int, timeout: float = 0.5):
    """Attempt to connect to a single TCP port. Returns (port, is_open)."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            return port, result == 0
    except socket.error:
        return port, False


def scan_ports(host: str, ports: range, timeout: float = 0.5, max_workers: int = 100):
    """Scan a range of ports concurrently and return a list of open ports."""
    open_ports = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(scan_port, host, port, timeout): port for port in ports
        }
        for future in as_completed(futures):
            port, is_open = future.result()
            if is_open:
                open_ports.append(port)
    return sorted(open_ports)


def main():
    parser = argparse.ArgumentParser(
        description="Simple TCP Port Scanner (for localhost / authorized use only)"
    )
    parser.add_argument(
        "host",
        nargs="?",
        default="127.0.0.1",
        help="Target host to scan (default: 127.0.0.1 / localhost)",
    )
    parser.add_argument(
        "-p",
        "--ports",
        default="1-1024",
        help="Port range to scan, e.g. '1-1024' or '80,443,8080' (default: 1-1024)",
    )
    parser.add_argument(
        "-t",
        "--timeout",
        type=float,
        default=0.5,
        help="Timeout in seconds per port (default: 0.5)",
    )
    args = parser.parse_args()

    # Parse port argument (range or comma-separated list)
    if "-" in args.ports:
        start, end = map(int, args.ports.split("-"))
        ports = range(start, end + 1)
    else:
        ports = [int(p.strip()) for p in args.ports.split(",")]

    try:
        target_ip = socket.gethostbyname(args.host)
    except socket.gaierror:
        print(f"[!] Could not resolve host: {args.host}")
        sys.exit(1)

    print("=" * 50)
    print(f"  Port Scanner Report")
    print("=" * 50)
    print(f"Target      : {args.host} ({target_ip})")
    print(f"Started at  : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 50)

    start_time = datetime.now()
    open_ports = scan_ports(target_ip, ports, timeout=args.timeout)
    duration = (datetime.now() - start_time).total_seconds()

    if open_ports:
        for port in open_ports:
            service = COMMON_PORTS.get(port, "Unknown")
            print(f"  Port {port:<6} OPEN    ({service})")
    else:
        print("  No open ports found in the given range.")

    print("-" * 50)
    print(f"Scan completed in {duration:.2f} seconds.")
    print("=" * 50)


if __name__ == "__main__":
    main()
