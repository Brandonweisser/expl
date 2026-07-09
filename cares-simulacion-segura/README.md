# Simulacion Segura de c-ares para Laboratorio

Este modulo es una segunda simulacion didactica, inspirada en el PoC de c-ares TCP UAF del repositorio principal, pero sin explotar nada real.

La idea es que entiendas el flujo completo que normalmente verias en clase cuando el profesor te da una URL con un endpoint vulnerable:

1. identificar la URL objetivo;
2. enviar una solicitud de prueba;
3. observar la respuesta;
4. revisar la evidencia generada por el servidor;
5. documentar el resultado.

## Lo que simula

El laboratorio modela una secuencia parecida a un flujo de red resolver/cleanup:

- una solicitud inicial representa el envio de una consulta;
- una segunda y tercera etapa representan respuestas o reintentos;
- al final se genera evidencia local en vez de ejecutar comandos.

No hay shell real, no hay payload real y no hay ejecucion de comandos externos.

## Archivos

- `server_lab.py`: servidor HTTP local con `/health` y `/run`.
- `poc_cliente.py`: cliente PoC que envia la secuencia de prueba.
- `evidence/CARES_SIMULACION_CONFIRMADA.marker`: evidencia generada cuando la prueba pasa.

## Requisitos

- Python 3.8+

## Idea de uso en clase

Si el profesor te da una URL del tipo:

```text
http://IP_DEL_PROFESOR:PUERTO/run
```

tu cliente debe apuntar exactamente a esa URL usando `--url`.

En esta simulacion no usas token. Solo la URL completa y la secuencia de prueba.

## Uso rapido

### 1. Levantar el servidor local

```powershell
python .\server_lab.py --host 127.0.0.1 --port 8101
```

### 2. Ejecutar el cliente PoC

```powershell
python .\poc_cliente.py --url http://127.0.0.1:8101/run --mode uaf_flow --query-id demo-query-01
```

### 3. Revisar evidencia

```powershell
Get-Content .\evidence\CARES_SIMULACION_CONFIRMADA.marker
```

## Si el profe te da una URL remota

Ejemplo:

```text
http://10.20.30.40:9000/run
```

Entonces el comando cambia solo en `--url`:

```powershell
python .\poc_cliente.py --url http://10.20.30.40:9000/run --mode uaf_flow --query-id demo-query-01
```

No cambias tu IP manualmente dentro del PoC. Tu IP queda registrada por el servidor en `remote_addr`.

## Si todo corre en una sola PC

Este es el caso mas facil para primera clase.

- servidor: `127.0.0.1`
- cliente: `127.0.0.1`

Comandos:

```powershell
python .\server_lab.py --host 127.0.0.1 --port 8101
python .\poc_cliente.py --url http://127.0.0.1:8101/run --mode uaf_flow --query-id demo-query-01
```

## Si el servidor corre en otra PC de la red

1. En la PC del servidor, obtener la IP LAN con `ipconfig`.
2. Levantar el servidor escuchando en todas las interfaces:

```powershell
python .\server_lab.py --host 0.0.0.0 --port 8101
```

3. En tu PC, apuntar al host real:

```powershell
python .\poc_cliente.py --url http://192.168.1.50:8101/run --mode uaf_flow --query-id demo-query-01
```

## Que veras en consola

### Respuesta exitosa

```text
{
  "ok": true,
  "message": "Simulacion c-ares activada de forma segura",
  "mode": "uaf_flow",
  "query_id": "demo-query-01",
  "evidence_file": "...\\CARES_SIMULACION_CONFIRMADA.marker"
}
```

### Marker esperado

```json
{
  "confirmed": true,
  "kind": "CARES_SIMULACION_SEGURA",
  "mode": "uaf_flow",
  "query_id": "demo-query-01",
  "sequence_len": 4,
  "remote_addr": "127.0.0.1",
  "time_utc": "2026-07-09T00:00:00+00:00",
  "note": "No se ejecuto ningun comando. Solo se registro la secuencia de prueba."
}
```

### Health check

```powershell
Invoke-RestMethod http://127.0.0.1:8101/health
```

## Parametros del cliente

- `--url`: aqui va la URL completa que te dieron o la URL local de tu laboratorio.
- `--mode`: selecciona el flujo de prueba, `uaf_flow` o `retry_flow`.
- `--query-id`: identifica la prueba y aparece en la evidencia.

## Logs de error utiles

- `HTTP 400: {"ok": false, "error": "unknown_mode"}` si el modo no es valido.
- `HTTP 400: {"ok": false, "error": "missing_query_id"}` si falta el id.
- `HTTP 400: {"ok": false, "error": "sequence_too_short"}` si la secuencia no tiene suficientes pasos.
- `HTTP 404: {"ok": false, "error": "not_found"}` si la ruta no existe.

## Como explicarlo en clase

Puedes decirlo asi:

- la URL del profesor va en `--url`;
- si te dan solo una URL, no inventas token ni credenciales;
- si todo corre en una sola maquina, usas `127.0.0.1`;
- si el servidor esta en otra PC, usas su IP LAN;
- el servidor guarda una evidencia local para demostrar que el flujo paso.

## Seguridad

- Solo escucha en la IP que le indiques.
- No ejecuta comandos externos.
- No usa shell.
- No requiere token.
- Solo genera un marker local como evidencia.
