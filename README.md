# Network Port Scanner

A simple, fast, multi-threaded TCP port scanner written in Python — built for
scanning **your own machine (localhost)** or systems you have **explicit
permission** to test.

> ⚠️ **Disclaimer:** Scanning networks/hosts without authorization is illegal
> in most jurisdictions. Only use this on `localhost` or systems you own /
> have written permission to test.

## Features

- 🚀 Multi-threaded scanning (fast, uses `ThreadPoolExecutor`)
- 🔍 Scan a single port, a list of ports, or a port range
- 🏷️ Identifies common services (HTTP, SSH, FTP, MySQL, etc.)
- ⏱️ Configurable timeout for slower networks
- 📊 Clean, readable report output

## Requirements

- Python 3.7+
- No external dependencies (uses only the standard library)

## Usage

```bash
# Scan localhost, default ports 1-1024
python3 port_scanner.py

# Scan a specific host
python3 port_scanner.py 192.168.1.10

# Scan a custom port range
python3 port_scanner.py 127.0.0.1 -p 1-65535

# Scan specific ports
python3 port_scanner.py 127.0.0.1 -p 22,80,443,8080

# Custom timeout (seconds)
python3 port_scanner.py 127.0.0.1 -t 1.0
```

## Example Output

```
==================================================
  Port Scanner Report
==================================================
Target      : 127.0.0.1 (127.0.0.1)
Started at  : 2026-08-25 14:32:10
--------------------------------------------------
  Port 22     OPEN    (SSH)
  Port 80     OPEN    (HTTP)
  Port 3306   OPEN    (MySQL)
--------------------------------------------------
Scan completed in 0.85 seconds.
==================================================
```

## How It Works

The scanner uses raw TCP `connect()` calls (`socket.connect_ex`) against each
port in the specified range. If the connection succeeds, the port is
considered open. Multiple ports are scanned in parallel using a thread pool
for speed.

## License

MIT
