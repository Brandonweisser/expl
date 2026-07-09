#!/usr/bin/env python3
import argparse
import json
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ALLOWED_MODES = {"uaf_flow", "retry_flow"}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class CaresLabHandler(BaseHTTPRequestHandler):
    server_version = "CaresLab/1.0"

    def _send_json(self, code: int, payload: dict) -> None:
        body = json.dumps(payload, ensure_ascii=True, indent=2).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args) -> None:
        # Salida breve para que el alumno vea el flujo en consola.
        print(f"[lab] {self.client_address[0]} - {format % args}")

    def do_GET(self) -> None:
        if self.path == "/health":
            self._send_json(
                200,
                {
                    "ok": True,
                    "lab": "cares-simulacion-segura",
                    "time_utc": utc_now(),
                    "modes": sorted(ALLOWED_MODES),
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

        mode = str(data.get("mode", ""))
        query_id = str(data.get("query_id", ""))
        sequence = data.get("sequence", [])

        if mode not in ALLOWED_MODES:
            self._send_json(400, {"ok": False, "error": "unknown_mode"})
            return

        if not query_id:
            self._send_json(400, {"ok": False, "error": "missing_query_id"})
            return

        if not isinstance(sequence, list) or len(sequence) < 2:
            self._send_json(400, {"ok": False, "error": "sequence_too_short"})
            return

        marker = {
            "confirmed": True,
            "kind": "CARES_SIMULACION_SEGURA",
            "mode": mode,
            "query_id": query_id,
            "sequence_len": len(sequence),
            "remote_addr": self.client_address[0],
            "time_utc": utc_now(),
            "note": "No se ejecuto ningun comando. Solo se registro la secuencia de prueba.",
        }

        marker_path = Path(self.server.marker_dir) / "CARES_SIMULACION_CONFIRMADA.marker"
        marker_path.write_text(json.dumps(marker, indent=2), encoding="utf-8")

        self._send_json(
            200,
            {
                "ok": True,
                "message": "Simulacion c-ares activada de forma segura",
                "mode": mode,
                "query_id": query_id,
                "evidence_file": str(marker_path),
            },
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Servidor de simulacion segura inspirado en c-ares")
    parser.add_argument("--host", default="127.0.0.1", help="Host de escucha")
    parser.add_argument("--port", default=8101, type=int, help="Puerto de escucha")
    parser.add_argument(
        "--marker-dir",
        default=str(Path(__file__).resolve().parent / "evidence"),
        help="Directorio donde escribir la evidencia",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    marker_dir = Path(args.marker_dir)
    marker_dir.mkdir(parents=True, exist_ok=True)

    httpd = ThreadingHTTPServer((args.host, args.port), CaresLabHandler)
    httpd.marker_dir = str(marker_dir)

    print(f"[lab] c-ares simulacion segura escuchando en http://{args.host}:{args.port}")
    print("[lab] GET  /health")
    print("[lab] POST /run")
    print("[lab] Ejemplo de mode: uaf_flow o retry_flow")
    print("[lab] Ctrl+C para detener")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[lab] Detenido por usuario")
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
