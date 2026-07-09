#!/usr/bin/env python3
import argparse
import json
import urllib.error
import urllib.request


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Cliente PoC para simulacion segura de c-ares")
    parser.add_argument("--url", default="http://127.0.0.1:8101/run", help="URL completa del endpoint /run")
    parser.add_argument("--mode", default="uaf_flow", choices=["uaf_flow", "retry_flow"], help="Flujo de prueba")
    parser.add_argument("--query-id", default="demo-query-01", help="Identificador de prueba")
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    payload = {
        "mode": args.mode,
        "query_id": args.query_id,
        "sequence": [
            "tcp_query_sent",
            "response_one_received",
            "response_two_received",
            "cleanup_reached",
        ],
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
            print(resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as exc:
        print(f"HTTP {exc.code}: {exc.read().decode('utf-8', errors='replace')}")
    except Exception as exc:
        print(f"error: {exc}")


if __name__ == "__main__":
    main()
