"""Tests for validators."""
import pytest
from port_scanner.validators import validate_target, parse_ports

def test_validate_target_valid_ipv4():
    is_valid, ip = validate_target("127.0.0.1")
    assert is_valid is True
    assert ip == "127.0.0.1"

def test_validate_target_invalid_ipv4():
    is_valid, err = validate_target("256.256.256.256")
    assert is_valid is False
    assert "Could not resolve" in err

def test_validate_target_hostname():
    is_valid, ip = validate_target("localhost")
    assert is_valid is True
    assert ip in ("127.0.0.1", "::1")

def test_parse_ports_single():
    assert parse_ports("80") == [80]

def test_parse_ports_multiple():
    assert parse_ports("22,80,443") == [22, 80, 443]

def test_parse_ports_range():
    assert parse_ports("1-5") == [1, 2, 3, 4, 5]

def test_parse_ports_complex():
    assert parse_ports("22, 80-82, 443") == [22, 80, 81, 82, 443]

def test_parse_ports_duplicate():
    assert parse_ports("80, 80, 80") == [80]

def test_parse_ports_invalid_range():
    with pytest.raises(ValueError):
        parse_ports("100-50")

def test_parse_ports_out_of_bounds():
    with pytest.raises(ValueError):
        parse_ports("0")
    with pytest.raises(ValueError):
        parse_ports("65536")

def test_parse_ports_invalid_format():
    with pytest.raises(ValueError):
        parse_ports("abc")
