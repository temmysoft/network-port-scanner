"""Input validation functions."""
import ipaddress
import socket
from typing import List, Tuple

def validate_target(target: str) -> Tuple[bool, str]:
    """
    Validate if the target is a valid IP address or resolvable hostname.
    Returns (is_valid, resolved_ip_or_error_msg).
    """
    try:
        # Check if it's a valid IPv4 or IPv6 address directly
        ip_obj = ipaddress.ip_address(target)
        return True, str(ip_obj)
    except ValueError:
        pass

    # Treat as hostname and try to resolve
    try:
        # gethostbyname only supports IPv4. getaddrinfo supports both.
        addr_info = socket.getaddrinfo(target, None)
        # return the first resolved IP
        if addr_info:
            return True, addr_info[0][4][0]
    except socket.gaierror:
        pass

    return False, f"Could not resolve target: {target}"

def parse_ports(port_input: str) -> List[int]:
    """
    Parse a port string into a sorted list of unique port numbers.
    Supports single ports, comma-separated lists, and ranges.
    e.g., "80", "22,80,443", "1-1000", "22,80,100-110"
    """
    ports = set()
    parts = port_input.split(",")
    for part in parts:
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            try:
                start_str, end_str = part.split("-", 1)
                start = int(start_str.strip())
                end = int(end_str.strip())
                if start > end:
                    raise ValueError(f"Invalid range: {part}")
                if start < 1 or end > 65535:
                    raise ValueError(f"Port out of range: {part}")
                ports.update(range(start, end + 1))
            except ValueError as e:
                raise ValueError(f"Invalid port range '{part}': {e}")
        else:
            try:
                port = int(part)
                if port < 1 or port > 65535:
                    raise ValueError(f"Port out of range: {port}")
                ports.add(port)
            except ValueError:
                raise ValueError(f"Invalid port: {part}")
    
    return sorted(list(ports))
