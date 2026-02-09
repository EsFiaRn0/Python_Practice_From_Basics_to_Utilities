"""
Get your public IP address.

Requires:
- pip install requests
- pip install public-ip
"""

from typing import Optional

import public_ip
import requests


def get_public_ip_via_http(timeout_seconds: int = 5) -> Optional[str]:
    """Fetch public IP using a simple HTTP endpoint."""
    try:
        response = requests.get("https://ident.me", timeout=timeout_seconds)
        response.raise_for_status()
        return response.text.strip()
    except requests.RequestException:
        return None


def get_public_ip_via_library() -> Optional[str]:
    """Fetch public IP using the public-ip library."""
    try:
        return public_ip.get()
    except Exception:
        return None


if __name__ == "__main__":
    ip_http = get_public_ip_via_http()
    ip_lib = get_public_ip_via_library()

    print("Public IP (HTTP):", ip_http or "Unavailable")
    print("Public IP (library):", ip_lib or "Unavailable")
