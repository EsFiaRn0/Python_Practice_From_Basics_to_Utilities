"""
    ping on Windows using os.system.
"""

import os


def ping(hostname: str) -> None:
    response = os.system(f"ping {hostname}")
    if response == 0:
        print(f"{hostname} is up")
    else:
        print(f"{hostname} is down")


if __name__ == "__main__":
    samples = ["localhost", "8.8.8.8", "linkedin.com", "invalid.domain"]
    for host in samples:
        ping(host)
