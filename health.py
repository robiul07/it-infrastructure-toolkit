"""Local, read-only system health snapshot (no telemetry or external calls)."""
import argparse
import json
import platform
import shutil

def snapshot(path):
    capacity = shutil.disk_usage(path)
    usage = round(capacity.used / capacity.total * 100, 1)
    return {
        "operating_system": platform.system(),
        "architecture": platform.machine(),
        "python_version": platform.python_version(),
        "disk_total_gib": round(capacity.total / 2**30, 2),
        "disk_free_gib": round(capacity.free / 2**30, 2),
        "disk_used_percent": usage,
        "disk_status": "WARNING" if usage >= 85 else "OK",
    }

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--path", default=".")
    args = p.parse_args()
    try:
        print(json.dumps(snapshot(args.path), indent=2))
    except OSError as error:
        p.error(str(error))

if __name__ == "__main__":
    main()
