#!/usr/bin/env python3
"""Scan FlightGear view numbers and save one screenshot per view."""
import os
import socket
import time
import urllib.request
from pathlib import Path

PORT = int(os.environ.get("TELNET_PORT", "5500"))
HTTP = int(os.environ.get("HTTP_PORT", "8080"))
OUT = Path(os.environ.get("OUT", "/tmp/fgcapture/views"))
OUT.mkdir(parents=True, exist_ok=True)

s = socket.create_connection(("localhost", PORT), timeout=10)
f = s.makefile("rw")
START=int(os.environ.get("VIEW_START","0"))
END=int(os.environ.get("VIEW_END","12"))
for v in range(START, END + 1):
    f.write(f"set /sim/current-view/view-number-raw {v}\n")
    f.flush()
    time.sleep(2)
    try:
        data = urllib.request.urlopen(
            f"http://localhost:{HTTP}/screenshot?type=jpg", timeout=15
        ).read()
        (OUT / f"view_{v:02d}.jpg").write_bytes(data)
        print(f"view {v}: {len(data)} bytes")
    except Exception as exc:  # noqa: BLE001
        print(f"view {v}: failed {exc}")
s.close()
