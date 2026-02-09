"""
Basic machine resource usage with psutil.

Requires: pip install psutil
"""

from __future__ import annotations

from typing import Iterable

import psutil


def _format_percentages(values: Iterable[float]) -> str:
    return ", ".join(f"{v:.1f}%" for v in values)


def show_cpu_usage(interval_seconds: float = 1.0) -> None:
    """Print CPU core counts, load average (if available), and usage per CPU."""
    physical = psutil.cpu_count(logical=False)
    logical = psutil.cpu_count(logical=True)
    print("Physical cores:", physical)
    print("Logical cores:", logical)

    if hasattr(psutil, "getloadavg"):
        try:
            load1, load5, load15 = psutil.getloadavg()
            print(f"Load average (1m, 5m, 15m): {load1:.2f}, {load5:.2f}, {load15:.2f}")
        except OSError:
            print("Load average: not available on this platform")

    usage = psutil.cpu_percent(interval=interval_seconds, percpu=True)
    print("CPU usage per core:", _format_percentages(usage))


if __name__ == "__main__":
    show_cpu_usage()
