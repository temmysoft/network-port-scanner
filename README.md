# Network Port Scanner

An educational, defensive-security TCP network port scanner written in Python.

**Disclaimer: Port scanning is a legitimate security technique when performed with authorization.**
This project is intended strictly for authorized security testing and learning on systems you own or have explicit permission to test. Do not use this tool on unauthorized networks or systems.

## Project Overview

This project implements a concurrent TCP connect scanner. It provides a robust, safe implementation for discovering listening TCP ports on a given target. It is designed to be an educational tool for learning about network programming, concurrent execution in Python, and foundational cybersecurity concepts.

## Problem Statement

Understanding network exposure is a critical aspect of defensive security. System administrators and security engineers need to know which services are accessible over the network to properly firewall and secure them. This tool demonstrates the fundamental mechanism of discovering open TCP ports without employing evasive or aggressive techniques.

## Learning Objectives

By developing and using this tool, you can learn:
- **Network Concepts**: The fundamentals of IP addressing, DNS resolution, and TCP/IP networking.
- **TCP Connection Process**: How a standard TCP 3-way handshake (SYN, SYN-ACK, ACK) establishes a connection.
- **Python Concurrency**: Using `concurrent.futures` to manage a ThreadPoolExecutor for efficient parallel execution.
- **Defensive Security**: The importance of knowing your network footprint and the concept of authorized security testing.

## TCP Connection Process

This scanner uses a "TCP Connect" scanning methodology. 
When scanning a port, the tool relies on the operating system's underlying socket API to initiate a full TCP 3-way handshake:
1. The scanner sends a `SYN` packet.
2. If the port is open, the target responds with a `SYN-ACK`.
3. The scanner completes the connection with an `ACK`, identifying the port as `OPEN`.
If the target responds with an `RST` (reset) packet, or if the connection times out, the port is identified as `CLOSED` (or filtered).

## Features

- **Target Validation**: Validates IPv4 and IPv6 addresses and resolves hostnames before scanning.
- **Flexible Port Selection**: Supports single ports, comma-separated lists, and port ranges (e.g., `80`, `22,80,443`, `1-1000`).
- **Concurrent Scanning**: Uses configurable thread pools to speed up scanning while preventing resource exhaustion.
- **Service Identification**: Provides a conservative guess of the likely service based on standard IANA port mappings (e.g., port 80 -> http).
- **Multiple Output Formats**: Supports terminal output, JSON, and CSV exports for integration into other tools or reporting.
- **Safety First**: Explicitly requires a target, prints authorization warnings, and does not automatically scan local subnets.

## Architecture

The project is structured as a modular Python package:
- `cli.py`: Handles command-line arguments and coordinates execution.
- `scanner.py`: Implements the concurrent socket connections.
- `models.py`: Defines data structures using `dataclasses`.
- `validators.py`: Handles IP, hostname, and port parsing logic.
- `output.py`: Manages the formatting and exporting of scan results.
- `services.py`: Contains port-to-service mapping definitions.

## Installation

Ensure you have Python 3.12 or higher installed.

```bash
# Clone the repository
git clone https://github.com/yourusername/network-port-scanner.git
cd network-port-scanner

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install the package
pip install -e .
```

## Usage

```bash
# Display help menu
python -m port_scanner --help

# Scan a single IP for specific ports
python -m port_scanner --target 192.168.1.10 --ports 22,80,443

# Scan a hostname for a range of ports
python -m port_scanner --target example.local --ports 1-1000

# Export results to JSON
python -m port_scanner --target 192.168.1.10 --ports 1-1000 --output results.json
```

## Example Output

```
================================================================================
WARNING: Authorized Use Only
This network port scanner is intended for educational and defensive security 
purposes only. You must only scan systems and networks that you own or have 
explicit, documented permission to test. Unauthorized port scanning may violate 
local, state, or federal laws.
================================================================================

Target: 192.168.1.10 (192.168.1.10)
Ports to scan: 3
Starting scan...

Scan report for 192.168.1.10 (192.168.1.10)
PORT       STATE      SERVICE (Likely)
----------------------------------------
22         OPEN       ssh
80         OPEN       http
----------------------------------------
Scanned 3 ports. Found 2 open ports.
```

## Testing

This project includes a comprehensive test suite covering validation, scanning logic (using controlled local test sockets), and output generation. No tests run against arbitrary external internet hosts.

```bash
# Install test dependencies
pip install -e ".[test]"

# Run tests
pytest tests/
```

## Security/Ethical Considerations

- **Authorization**: Never scan systems you do not own or have explicit authorization to test.
- **Impact**: Port scanning can sometimes disrupt fragile systems. Use the `--workers` and `--timeout` parameters to reduce the speed and aggressiveness of the scan.
- **Not a vulnerability scanner**: This tool only identifies listening ports. It does not exploit services, perform credential attacks, or identify specific software versions.

## Limitations

- Uses full TCP connect scanning, which is easily logged by target systems and firewalls (not stealthy).
- Cannot bypass firewalls or determine if a port is "filtered" vs "closed" with the precision of raw socket manipulation (like Nmap's SYN scan).
- Service identification is based solely on port number mapping, not on actual service banner grabbing or application-level probing.

## Future Improvements

- Add banner grabbing to identify actual running services.
- Add support for scanning multiple targets from a file.
- Add more robust IPv6 handling and testing.

## License

MIT License. See `LICENSE` for more information.
