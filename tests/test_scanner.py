"""Tests for core scanner logic."""
import socket
import pytest
from port_scanner.scanner import scan_port, run_scan
from port_scanner.models import TargetConfig

def test_scan_port_open():
    # We test against a dummy local server socket we create
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('127.0.0.1', 0))
        s.listen(1)
        port = s.getsockname()[1]
        
        result = scan_port('127.0.0.1', port, timeout=1.0)
        
        assert result.port == port
        assert result.state == "OPEN"

def test_scan_port_closed():
    # Pick a port that is very likely closed
    port = 65432
    result = scan_port('127.0.0.1', port, timeout=0.1)
    
    assert result.port == port
    assert result.state == "CLOSED"

def test_run_scan():
    config = TargetConfig(
        target="127.0.0.1",
        ip="127.0.0.1",
        ports=[65431, 65432, 65433],
        timeout=0.1,
        workers=3
    )
    
    result = run_scan(config)
    
    assert result.target == "127.0.0.1"
    assert result.ip == "127.0.0.1"
    assert len(result.ports) == 3
    # They should be sorted
    assert [p.port for p in result.ports] == [65431, 65432, 65433]
