"""Offline check of device counts, peak temperatures and temperature-filter consistency."""
import json
from pathlib import Path
from collections import Counter
from math import isclose

base = Path(__file__).resolve().parents[1] / "evidence"
def load(name):
    return json.loads((base / name).read_text(encoding="utf-8-sig"))

devices = load("cosmos-device-summary.json")
windows = load("cosmos-overheating-windows.json")
alerts = load("overheating-events-transcript.json")
telemetry = load("simulator-transcript-telemetry.json")
assert len(telemetry) == 20
assert len(alerts) == 6
assert len(windows) == 5
assert sum(d["windows"] for d in devices) == 15
assert all(a["temperature"] > 30 for a in alerts)
assert all(w["maxTemp"] > 30 for w in windows)
assert len({(r["deviceId"],r["messageId"]) for r in telemetry}) == len(telemetry)
assert Counter((r["deviceId"],r["temperature"]) for r in telemetry if r["temperature"] > 30) == Counter((a["deviceId"],a["temperature"]) for a in alerts)
for device in devices:
    readings = [r for r in telemetry if r["deviceId"] == device["deviceId"]]
    assert len(readings) == device["totalReadings"]
    assert isclose(max(r["temperature"] for r in readings), device["peakTemperature"])
    print(f'{device["deviceId"]}: {len(readings)} readings; {device["windows"]} windows; peak={device["peakTemperature"]:.2f} C')
print("PASS: 20 simulator temperature readings, 6 matching overheating events, 15 Cosmos windows, 5 affected windows.")
print("Scope: compares supplied exports and transcript data, not original Azure raw blob bytes.")
