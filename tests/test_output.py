"""Tests for output formatters."""
import os
import json
import csv
from port_scanner.models import ScanResult, PortResult
from port_scanner.output import write_json, write_csv

def test_write_json(tmpdir):
    result = ScanResult(
        target="example.local",
        ip="192.168.1.10",
        ports=[
            PortResult(port=80, state="OPEN", service="http"),
            PortResult(port=443, state="CLOSED", service="https")
        ]
    )
    
    file_path = os.path.join(tmpdir, "out.json")
    write_json(result, file_path)
    
    assert os.path.exists(file_path)
    
    with open(file_path, 'r') as f:
        data = json.load(f)
        
    assert data["target"] == "example.local"
    assert data["ip"] == "192.168.1.10"
    assert len(data["ports"]) == 2
    assert data["ports"][0]["port"] == 80
    assert data["ports"][0]["state"] == "OPEN"
    assert data["ports"][0]["service"] == "http"

def test_write_csv(tmpdir):
    result = ScanResult(
        target="example.local",
        ip="192.168.1.10",
        ports=[
            PortResult(port=80, state="OPEN", service="http")
        ]
    )
    
    file_path = os.path.join(tmpdir, "out.csv")
    write_csv(result, file_path)
    
    assert os.path.exists(file_path)
    
    with open(file_path, 'r', newline='') as f:
        reader = csv.reader(f)
        rows = list(reader)
        
    assert len(rows) == 2
    assert rows[0] == ["Target", "IP", "Port", "State", "Service"]
    assert rows[1] == ["example.local", "192.168.1.10", "80", "OPEN", "http"]
