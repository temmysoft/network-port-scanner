"""Data models for the port scanner."""
from dataclasses import dataclass
from typing import List, Optional

@dataclass
class TargetConfig:
    """Configuration for a scan target."""
    target: str  # Original target input (IP or hostname)
    ip: str      # Resolved IP address
    ports: List[int]
    timeout: float
    workers: int

@dataclass
class PortResult:
    """Result of scanning a single port."""
    port: int
    state: str       # "OPEN", "CLOSED", or "FILTERED"
    service: str     # "Likely service based on port"

@dataclass
class ScanResult:
    """Complete results of a scan operation."""
    target: str
    ip: str
    ports: List[PortResult]
