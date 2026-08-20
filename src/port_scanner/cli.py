"""Command line interface for the port scanner."""
import argparse
import sys
import logging
from typing import List

from .models import TargetConfig
from .validators import validate_target, parse_ports
from .scanner import run_scan
from .output import format_terminal, write_json, write_csv

# Setup basic logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

AUTHORIZATION_WARNING = """
================================================================================
WARNING: Authorized Use Only
This network port scanner is intended for educational and defensive security 
purposes only. You must only scan systems and networks that you own or have 
explicit, documented permission to test. Unauthorized port scanning may violate 
local, state, or federal laws.
================================================================================
"""

def print_warning():
    """Print the authorization warning before proceeding."""
    print(AUTHORIZATION_WARNING)

def setup_parser() -> argparse.ArgumentParser:
    """Setup and return the argument parser."""
    parser = argparse.ArgumentParser(
        description="Educational Defensive-Security Network Port Scanner",
        epilog="Example: port-scanner --target 192.168.1.10 --ports 22,80,443"
    )
    
    parser.add_argument(
        "-t", "--target", 
        required=True, 
        help="Target IP address or hostname to scan"
    )
    parser.add_argument(
        "-p", "--ports", 
        required=True, 
        help="Ports to scan (e.g., '80', '22,80,443', '1-1000')"
    )
    parser.add_argument(
        "--timeout", 
        type=float, 
        default=1.0, 
        help="Connection timeout in seconds (default: 1.0)"
    )
    parser.add_argument(
        "--workers", 
        type=int, 
        default=50, 
        help="Number of concurrent worker threads (default: 50, max: 100)"
    )
    parser.add_argument(
        "-o", "--output", 
        help="Output file path (must end in .json or .csv)"
    )
    
    return parser

def main():
    """Main execution flow for the CLI."""
    parser = setup_parser()
    args = parser.parse_args()

    print_warning()

    # Validate target
    is_valid, resolved_ip = validate_target(args.target)
    if not is_valid:
        logger.error(resolved_ip)
        sys.exit(1)

    # Parse and validate ports
    try:
        ports = parse_ports(args.ports)
    except ValueError as e:
        logger.error(str(e))
        sys.exit(1)

    if not ports:
        logger.error("No valid ports specified.")
        sys.exit(1)

    print(f"Target: {args.target} ({resolved_ip})")
    print(f"Ports to scan: {len(ports)}")
    print("Starting scan...")

    # Create config
    config = TargetConfig(
        target=args.target,
        ip=resolved_ip,
        ports=ports,
        timeout=args.timeout,
        workers=args.workers
    )

    # Run scan
    try:
        result = run_scan(config)
    except KeyboardInterrupt:
        logger.warning("\nScan interrupted by user.")
        sys.exit(130)
    except Exception as e:
        logger.error(f"An unexpected error occurred during scanning: {e}")
        sys.exit(1)

    # Handle output
    format_terminal(result)
    
    if args.output:
        if args.output.lower().endswith(".json"):
            write_json(result, args.output)
        elif args.output.lower().endswith(".csv"):
            write_csv(result, args.output)
        else:
            logger.error("Output file must end with .json or .csv")
            sys.exit(1)

if __name__ == "__main__":
    main()
