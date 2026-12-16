import base64
import hashlib
import ipaddress
import math
import re


def entropy_bits(password: str) -> float:
    """Estimated entropy from the character classes a password uses."""
    pools = [(r"[a-z]", 26), (r"[A-Z]", 26), (r"[0-9]", 10), (r"[^a-zA-Z0-9]", 33)]
    size = sum(n for rx, n in pools if re.search(rx, password))
    return round(len(password) * math.log2(size), 2) if size else 0.0


def cidr_info(cidr: str) -> dict:
    """Network address, broadcast and usable host count for an IPv4/IPv6 CIDR."""
    net = ipaddress.ip_network(cidr, strict=False)
    usable = net.num_addresses - 2 if net.version == 4 and net.prefixlen < 31 else net.num_addresses
    return {"network": str(net.network_address), "broadcast": str(net.broadcast_address),
            "usable_hosts": usable, "private": net.is_private}


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def is_valid_domain(name: str) -> bool:
    """RFC 1035-style hostname check (labels 1-63 chars, total <= 253)."""
    if len(name) > 253 or not name:
        return False
    label = re.compile(r"^(?!-)[A-Za-z0-9-]{1,63}(?<!-)$")
    return all(label.match(p) for p in name.rstrip(".").split("."))


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()
