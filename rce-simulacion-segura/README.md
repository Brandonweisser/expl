# Simulacion Segura de RCE para Laboratorio

Este modulo es una simulacion didactica de flujo RCE para entorno academico.

## Objetivo

Demostrar el flujo de validacion de una ejecucion remota sin ejecutar comandos arbitrarios ni payloads reales.

## Archivos

- `server_lab.py`: servidor HTTP local con endpoint de prueba.
- `poc_cliente.py`: cliente PoC que envia una solicitud de activacion.
- `evidence/RCE_SIMULACION_CONFIRMADA.marker`: evidencia generada tras una activacion valida.

## Requisitos

- Python 3.8+

## Uso rapido

1. Iniciar servidor:

```powershell
python .\server_lab.py --host 127.0.0.1 --port 8099
```

2. En otra terminal, lanzar cliente PoC:

```powershell
python .\poc_cliente.py --url http://127.0.0.1:8099/run --token LAB_DEMO_ONLY --scenario calc_simulada
```

3. Verificar evidencia:

```powershell
Get-Content .\evidence\RCE_SIMULACION_CONFIRMADA.marker
```

## Donde va la URL del profe y donde va tu IP

Para evitar confusion, separa siempre estos 3 conceptos:

- URL objetivo: es la URL del servicio que vas a probar con el cliente PoC.
- IP del servidor: es la IP de la maquina donde corre el servicio objetivo.
- Tu IP: es la IP de tu maquina desde donde ejecutas el cliente PoC.

En este laboratorio, la URL objetivo siempre se pasa en el parametro `--url` del archivo `poc_cliente.py`.

Ejemplo general:

```powershell
python .\poc_cliente.py --url http://IP_O_HOST_DEL_SERVIDOR:PUERTO/run --token LAB_DEMO_ONLY --scenario calc_simulada
```

### Caso A: Todo en la misma PC

Si servidor y cliente corren en tu misma maquina:

- servidor: `127.0.0.1:8099`
- cliente: usa `http://127.0.0.1:8099/run`

Comandos:

```powershell
python .\server_lab.py --host 127.0.0.1 --port 8099
python .\poc_cliente.py --url http://127.0.0.1:8099/run --token LAB_DEMO_ONLY --scenario calc_simulada
```

### Caso B: Profe te da una URL remota de laboratorio

Si el profesor te da, por ejemplo, `http://10.20.30.40:9000/run`:

- NO cambias tu IP manualmente en el script.
- Solo cambias `--url` en el cliente PoC.
- El servidor remoto vera tu IP automaticamente al recibir la conexion.

Comando:

```powershell
python .\poc_cliente.py --url http://10.20.30.40:9000/run --token LAB_DEMO_ONLY --scenario calc_simulada
```

### Caso C: Tu servidor en una PC y cliente en otra PC de la misma red

1. En la PC servidor, obten su IP LAN (por ejemplo `192.168.1.50`).
2. Inicia servidor escuchando en todas las interfaces:

```powershell
python .\server_lab.py --host 0.0.0.0 --port 8099
```

3. En la PC cliente, apunta a esa IP:

```powershell
python .\poc_cliente.py --url http://192.168.1.50:8099/run --token LAB_DEMO_ONLY --scenario calc_simulada
```

4. Si falla la conexion, revisar firewall y que ambas PCs esten en la misma red.

## Como saber tu IP rapido (Windows)

```powershell
ipconfig
```

Busca "IPv4 Address" en el adaptador que estas usando (Wi-Fi o Ethernet).

## Logs esperados en clase

Respuesta correcta del cliente:

```text
{"ok": true, "message": "Simulacion RCE activada de forma segura", "scenario": "calc_simulada", "evidence_file": "...\\RCE_SIMULACION_CONFIRMADA.marker", "note": "No se ejecuto ningun comando del usuario"}
```

Error de token:

```text
HTTP 403: {"ok": false, "error": "invalid_lab_token"}
```

Error de escenario:

```text
HTTP 400: {"ok": false, "error": "unknown_scenario"}
```

Contenido esperado del marker:

```json
{
  "confirmed": true,
  "kind": "RCE_SIMULACION_SEGURA",
  "scenario": "calc_simulada",
  "remote_addr": "127.0.0.1",
  "timestamp_utc": "2026-07-09T00:00:00+00:00"
}
```

Nota importante: `remote_addr` es la IP de quien envio la solicitud al servidor.

## Endpoint

- `GET /health`: estado del laboratorio.
- `POST /run`: activacion de simulacion.

Payload ejemplo:

```json
{
  "lab_token": "LAB_DEMO_ONLY",
  "scenario": "calc_simulada",
  "user_input_command": "calc.exe"
}
```

Nota: `user_input_command` se ignora a proposito. El servidor nunca ejecuta comandos enviados por el cliente.

## Seguridad

- Solo escucha en localhost por defecto.
- Requiere token de laboratorio.
- Solo permite escenarios definidos en lista blanca.
- Crea evidencia local en lugar de ejecutar comandos del usuario.
