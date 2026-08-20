"""Core TCP port scanning logic."""
import socket
import concurrent.futures
from typing import List

from .models import TargetConfig, PortResult, ScanResult
from .services import get_service_name

def scan_port(ip: str, port: int, timeout: float) -> PortResult:
    """
    Attempt to connect to a specific port on the target IP.
    Returns a PortResult indicating if the port is OPEN or CLOSED.
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        try:
            result = sock.connect_ex((ip, port))
            if result == 0:
                state = "OPEN"
            else:
                state = "CLOSED"
        except (socket.timeout, ConnectionRefusedError):
            state = "CLOSED"
        except socket.error:
            # Other socket errors might indicate filtering, but conservatively we report CLOSED or error.
            state = "CLOSED"

    service = get_service_name(port)
    return PortResult(port=port, state=state, service=service)

def run_scan(config: TargetConfig) -> ScanResult:
    """
    Run the port scan based on the provided configuration.
    Uses a ThreadPoolExecutor for concurrent scanning.
    """
    results: List[PortResult] = []
    
    # Cap workers to a sensible limit to prevent resource exhaustion
    max_workers = min(config.workers, len(config.ports), 100)
    if max_workers == 0:
        max_workers = 1

    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Submit all tasks
        future_to_port = {
            executor.submit(scan_port, config.ip, port, config.timeout): port 
            for port in config.ports
        }
        
        # Gather results as they complete
        for future in concurrent.futures.as_completed(future_to_port):
            try:
                port_result = future.result()
                results.append(port_result)
            except Exception as exc:
                # If a thread fails entirely, record it as closed with error
                port = future_to_port[future]
                results.append(PortResult(port=port, state="ERROR", service="unknown"))
                
    # Sort results by port number for cleaner output
    results.sort(key=lambda x: x.port)
    
    return ScanResult(
        target=config.target,
        ip=config.ip,
        ports=results
    )
