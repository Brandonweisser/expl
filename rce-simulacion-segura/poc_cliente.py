#!/usr/bin/env python3
import argparse
import json
import urllib.error
import urllib.request


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Cliente PoC para simulacion RCE segura")
    parser.add_argument("--url", default="http://127.0.0.1:8099/run", help="URL del endpoint /run")
    parser.add_argument("--token", default="LAB_DEMO_ONLY", help="Token de laboratorio")
    parser.add_argument(
        "--scenario",
        default="calc_simulada",
        choices=["marker", "calc_simulada"],
        help="Escenario de simulacion",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    payload = {
        "lab_token": args.token,
        "scenario": args.scenario,
        "user_input_command": "calc.exe",
    }

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        args.url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            print(body)
    except urllib.error.HTTPError as exc:
        print(f"HTTP {exc.code}: {exc.read().decode('utf-8', errors='replace')}")
    except Exception as exc:
        print(f"error: {exc}")


if __name__ == "__main__":
    main()
