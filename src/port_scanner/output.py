"""Output formatting and writing."""
import json
import csv
import sys
from typing import List
from .models import ScanResult, PortResult

def format_terminal(result: ScanResult) -> None:
    """Print the scan results to the terminal."""
    print(f"\nScan report for {result.target} ({result.ip})")
    
    open_ports = [p for p in result.ports if p.state == "OPEN"]
    
    if not open_ports:
        print("No open ports found.")
        return
        
    print(f"{'PORT':<10} {'STATE':<10} {'SERVICE (Likely)'}")
    print("-" * 40)
    for port_res in open_ports:
        print(f"{port_res.port:<10} {port_res.state:<10} {port_res.service}")
    print("-" * 40)
    print(f"Scanned {len(result.ports)} ports. Found {len(open_ports)} open ports.\n")

def write_json(result: ScanResult, filename: str) -> None:
    """Write scan results to a JSON file."""
    data = {
        "target": result.target,
        "ip": result.ip,
        "ports": [
            {
                "port": p.port,
                "state": p.state,
                "service": p.service
            } for p in result.ports
        ]
    }
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
    print(f"Results successfully saved to JSON: {filename}")

def write_csv(result: ScanResult, filename: str) -> None:
    """Write scan results to a CSV file."""
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["Target", "IP", "Port", "State", "Service"])
        for p in result.ports:
            writer.writerow([result.target, result.ip, p.port, p.state, p.service])
    print(f"Results successfully saved to CSV: {filename}")
