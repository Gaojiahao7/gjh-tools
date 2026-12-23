#!/usr/bin/env python3
"""Rank host:port endpoints by real TCP connect latency.

Usage: python3 node-latency-test.py nodes.txt [rounds]

Each line of nodes.txt is `host:port` (an optional `#comment` is kept in the
output). Every endpoint is probed `rounds` times (default 3); endpoints are
printed fastest-first by median connect time, unreachable ones last.
"""
import socket
import statistics
import sys
import time
from concurrent.futures import ThreadPoolExecutor


def probe(host, port, rounds, timeout=3.0):
    times = []
    for _ in range(rounds):
        start = time.perf_counter()
        try:
            with socket.create_connection((host, port), timeout=timeout):
                times.append((time.perf_counter() - start) * 1000)
        except OSError:
            pass
    return statistics.median(times) if times else None


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    entries = []
    with open(sys.argv[1], encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            addr, _, comment = line.partition("#")
            host, _, port = addr.strip().rpartition(":")
            entries.append((host, int(port), comment.strip()))

    with ThreadPoolExecutor(max_workers=50) as pool:
        medians = list(pool.map(lambda e: probe(e[0], e[1], rounds), entries))

    ranked = sorted(zip(entries, medians),
                    key=lambda x: (x[1] is None, x[1] or 0))
    for (host, port, comment), median in ranked:
        label = f"{host}:{port}" + (f"  # {comment}" if comment else "")
        print(f"{median:8.1f} ms  {label}" if median is not None
              else f"   unreachable  {label}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
