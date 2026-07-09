#!/usr/bin/env python3
import argparse
import json
import os
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

LAB_TOKEN = "LAB_DEMO_ONLY"
ALLOWED_SCENARIOS = {
    "marker": "Solo crea marcador de evidencia",
    "calc_simulada": "Simula ejecucion de calculadora sin lanzar procesos externos",
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class LabHandler(BaseHTTPRequestHandler):
    server_version = "LabRCE/1.0"

    def _send_json(self, code: int, payload: dict) -> None:
        body = json.dumps(payload, ensure_ascii=True).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path == "/health":
            self._send_json(
                200,
                {
                    "ok": True,
                    "mode": "simulacion_segura",
                    "scenarios": list(ALLOWED_SCENARIOS.keys()),
                    "time": utc_now(),
                },
            )
            return

        self._send_json(404, {"ok": False, "error": "not_found"})

    def do_POST(self) -> None:
        if self.path != "/run":
            self._send_json(404, {"ok": False, "error": "not_found"})
            return

        content_len = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(content_len)

        try:
            data = json.loads(raw.decode("utf-8"))
        except Exception:
            self._send_json(400, {"ok": False, "error": "invalid_json"})
            return

        token = str(data.get("lab_token", ""))
        scenario = str(data.get("scenario", ""))

        if token != LAB_TOKEN:
            self._send_json(403, {"ok": False, "error": "invalid_lab_token"})
            return

        if scenario not in ALLOWED_SCENARIOS:
            self._send_json(400, {"ok": False, "error": "unknown_scenario"})
            return

        # Evidencia: escribimos un marcador local en lugar de ejecutar comandos arbitrarios.
        marker = {
            "confirmed": True,
            "kind": "RCE_SIMULACION_SEGURA",
            "scenario": scenario,
            "remote_addr": self.client_address[0],
            "timestamp_utc": utc_now(),
        }

        marker_path = Path(self.server.marker_dir) / "RCE_SIMULACION_CONFIRMADA.marker"
        marker_path.write_text(json.dumps(marker, indent=2), encoding="utf-8")

        self._send_json(
            200,
            {
                "ok": True,
                "message": "Simulacion RCE activada de forma segura",
                "scenario": scenario,
                "evidence_file": str(marker_path),
                "note": "No se ejecuto ningun comando del usuario",
            },
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Servidor de simulacion RCE segura para laboratorio")
    parser.add_argument("--host", default="127.0.0.1", help="Host de escucha")
    parser.add_argument("--port", default=8099, type=int, help="Puerto de escucha")
    parser.add_argument(
        "--marker-dir",
        default=str(Path(__file__).resolve().parent / "evidence"),
        help="Directorio para archivo marcador",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    marker_dir = Path(args.marker_dir)
    marker_dir.mkdir(parents=True, exist_ok=True)

    httpd = ThreadingHTTPServer((args.host, args.port), LabHandler)
    httpd.marker_dir = str(marker_dir)

    print(f"[lab] Simulacion RCE segura escuchando en http://{args.host}:{args.port}")
    print("[lab] Endpoint GET  /health")
    print("[lab] Endpoint POST /run")
    print("[lab] Token demo requerido: LAB_DEMO_ONLY")
    print("[lab] Ctrl+C para detener")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[lab] Detenido por usuario")
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
