# Exploitarium - Archivo de Investigación de Vulnerabilidades

**Exploitarium** es un repositorio consolidado que contiene pruebas de concepto (PoC) públicas e investigaciones documentadas sobre vulnerabilidades de seguridad. Es un archivo completo de investigación en ciberseguridad enfocado en descubrimientos de vulnerabilidades de día cero y otras vulnerabilidades críticas.

## 📋 Descripción General

La mayoría de las carpetas contienen repositorios PoC anteriores mantenidos como archivos independientes, preservando el README original y los archivos rastreados. Las nuevas entradas de investigación se agregan directamente aquí como carpetas autónomas.

Este proyecto fue desarrollado utilizando una metodología de fuzzing automatizada con IA siguiendo un flujo de trabajo estricto. Cada prueba de concepto ha sido verificada manualmente y revisada cuidadosamente para garantizar precisión y calidad.

## 📊 CVEs Asignados

Se han asignado los siguientes CVEs basados en la investigación en este repositorio:

```
CVE-2026-58049
CVE-2026-58050
CVE-2026-58051
CVE-2026-58052
CVE-2026-58053
CVE-2026-58054
CVE-2026-58055
CVE-2026-58056
CVE-2026-58057
CVE-2026-58058
CVE-2026-58592
CVE-2026-58593
```

## 🗂️ Contenido del Repositorio

### Vulnerabilidades de Seguridad

| Carpeta | Descripción | Tipo |
| --- | --- | --- |
| `7zip-rar5-motw-chain-poc` | Cadena de vulnerabilidad Mark-of-the-Web en 7-Zip RAR5 | Bypass de Seguridad |
| `anydesk-printer-com-impersonation-poc` | Suplantación COM de impresora en AnyDesk | Escalada de Privilegios |
| `c-ares-tcp-uaf-calc-poc` | Vulnerabilidad Use-After-Free en c-ares TCP | RCE |
| `curl-smtp-expn-recipient-crlf-injection` | Inyección CRLF en SMTP EXPN de cURL | Inyección |
| `discourse-scoped-api-key-preauth-bypass` | Bypass de autenticación previa con clave API limitada | Bypass de Autenticación |
| `docker-cp-copyout-destination-escape` | Escape de destino en `docker cp` | Escape de Contenedor |
| `ffmpeg-rasc-dlta-calc-poc` | Vulnerabilidad RASC DLTA en FFmpeg | RCE |
| `firefox-smartwindow-private-url-exfil-poc` | Exfiltración de URL privadas en Firefox Smart Window | Robo de Datos |
| `floci-apigateway-vtl-rce-poc` | RCE y Bypass de Scope IAM en API Gateway de Floci | RCE |
| `flowise-mcp-env-case-bypass-poc` | Bypass de verificación de mayúsculas en variables MCP de Flowise | Bypass |
| `ghidra-12.1.2-rce-ace-calc-poc` | RCE en Ghidra 12.1.2 | RCE |
| `gitea-act-runner-container-options-poc` | Inyección de opciones de contenedor en Gitea Act Runner | RCE |
| `gogs-admin-csrf-git-hook-rce-poc` | CSRF + RCE de Git Hook en Gogs Admin | RCE |
| `imagemagick-gs-delegate-hijack-poc` | Secuestro de delegado en ImageMagick con Ghostscript | RCE |
| `ladybird-wasm-esm-host-function-rce-poc` | RCE a través de Host Functions en Ladybird WebAssembly ESM | RCE |
| `libarchive-zip-debuginfod-size-boundary` | Vulnerabilidad de límite de tamaño en ZIP debuginfod de libarchive | OOB Read |
| `libssh2-cve-2026-55200-poc` | Vulnerabilidad de desbordamiento de enteros en libssh2 | RCE |
| `libssh2-publickey-list-calc-poc` | Vulnerabilidad en listado de claves públicas de libssh2 | RCE |
| `lunar-modrinth-chain-poc` | Cadena de vulnerabilidades en Lunar Client Modrinth | XSS |
| `mybb-limited-acp-to-admin` | Escalada de privilegios de ACP limitado a administrador en MyBB | Escalada |
| `nextcloud-federated-share-bearer-token-poc` | Vulnerabilidad de token portador en compartición federada de Nextcloud | Bypass |
| `nextjs-unstable-cache-object-argument-collision` | Colisión de argumentos de objeto en Next.js unstable_cache | Cache Poisoning |
| `nghttp2-nghttpx-upgrade-queue-poison-poc` | Envenenamiento de cola de actualización en nghttp2 nghttpx | DOS |
| `nmap-ipv6-extlen-wrap-poc` | Desbordamiento de longitud de extensión IPv6 en Nmap | Buffer Overflow |
| `nodebb-activitypub-attributedto-local-uid-spoof-poc` | Suplantación de UID local en ActivityPub de NodeBB | Suplantación |
| `objdump-dlx-calc-poc` | Escritura fuera de límites en objdump DLX | Buffer Overflow |
| `openvpn-connect-echo-script-ace-poc` | Ejecución de código arbitrario en script echo de OpenVPN Connect | RCE |
| `php857-streambucket-soap-rce-rpoc` | RCE a través de StreamBucket SOAP en PHP 8.5.7 | RCE |
| `pillow-imagecms-output-mode-oob-poc` | Lectura fuera de límites en ImageCMS Pillow | OOB Read |
| `qemu-cxl-type3-mailbox-escape-poc` | Escape de buzón CXL Type3 en QEMU | Escape de VM |
| `redis-vset-duplicate-hnsw-id-rce-poc` | RCE en VSET duplicado con ID HNSW en Redis | RCE |
| `rustdesk-session-permission-pocs` | Múltiples PoCs de permisos de sesión en RustDesk | Escalada |
| `systeminformer-phsvc-trusted-host-lpe-poc` | LPE de host confiable en phsvc de System Informer | Escalada |
| `vlc-vp9-reschange-crash-poc` | Crash por cambio de resolución VP9 en VLC | DOS |

## 🔧 Componentes Principales

### Pruebas de Concepto Basadas en Python

Varios PoCs están escritos en Python e incluyen:
- **Servidores de explotación maliciosos** que demuestran vulnerabilidades en clientes
- **Controladores de explotación** que ejecutan ataques contra objetivos vulnerables
- **Verificadores de vulnerabilidad** que validan la presencia de defectos
- **Utilidades de construcción** que preparan payloads especializados

### Pruebas de Concepto Basadas en C

Los PoCs en C incluyen:
- **Harnesses vulnerables** que modelan la vulnerabilidad de manera controlada
- **Drivers de explotación** que ejecutan payloads contra objetivos compilados localmente
- **Verificadores de aritmética** que validan cálculos numéricos problemáticos
- **Pruebas autónomas** que se pueden compilar y ejecutar directamente

### Pruebas de Concepto Basadas en JavaScript/Node.js

Algunos PoCs utilizan JavaScript/Node.js para:
- **Servidores web** que alojan payloads XSS o CSRF
- **Clientes de protocolo** que interactúan con servicios vulnerables
- **Herramientas de compilación** para generar archivos especiales o payloads
- **Demostraciones interactivas** que muestran cadenas de ataque

### Pruebas de Concepto Basadas en Rust

Los PoCs en Rust incluyen:
- **Herramientas especializadas** que generan payloads u "frames"
- **Clientes de protocolo** que implementan protocolos personalizados
- **Verificadores** que validan condiciones de vulnerabilidad

### Pruebas de Concepto Basadas en HTML/Shell

Otros PoCs incluyen:
- **Páginas HTML independientes** con payloads XSS autónomos
- **Scripts shell** que automaticzan procesos de verificación o compilación
- **Archivos de demostración** que requieren configuración manual

## 📖 Estructura de Carpetas

Cada carpeta de vulnerabilidad contiene típicamente:

```
nombre-vulnerabilidad-poc/
├── README.md              # Documentación detallada de la vulnerabilidad
├── poc.py (o .c, .js, etc) # Código de prueba de concepto
├── requirements.txt       # Dependencias de Python (si aplica)
├── poc/                   # Subcarpeta con componentes adicionales
│   ├── exploit.py         # Driver de explotación
│   ├── server.py          # Servidor de ataque
│   └── ...
├── scripts/               # Scripts de compilación y ejecución
│   ├── build.sh          # Instrucciones de compilación
│   └── run.sh            # Instrucciones de ejecución
├── evidence/             # Pruebas de funcionamiento
│   ├── screenshot.png    # Capturas de pantalla
│   ├── output.txt        # Salida de ejecución
│   └── ...
├── docs/                 # Documentación adicional
└── pocs/                 # Múltiples variaciones de PoC
```

## 🚀 Cómo Usar Este Repositorio

### Prerrequisitos

- Python 3.7+ para PoCs basados en Python
- GCC o Clang para PoCs basados en C
- Node.js 14+ para PoCs basados en JavaScript
- Rust toolchain para PoCs basados en Rust
- curl, git, y herramientas CLI estándar

### Instalación Básica

```bash
# Clonar el repositorio
git clone https://github.com/bikini/exploitarium.git
cd exploitarium

# Instalar dependencias de Python (si aplica)
pip install -r requirements.txt
```

### Ejecutar un PoC Específico

Cada carpeta incluye instrucciones detalladas en su archivo README. Ejemplo general:

```bash
# Navegar a la carpeta de vulnerabilidad
cd nombre-vulnerabilidad-poc/

# Leer instrucciones específicas
cat README.md

# Ejecutar el PoC
python poc.py
# o
./scripts/build.sh && ./scripts/run.sh
```

## 📝 Detalles de Ejemplos Destacados

### libssh2 CVE-2026-55200 - Desbordamiento de Enteros

Una vulnerabilidad crítica de desbordamiento de enteros en la librería libssh2 que permite ejecución remota de código (RCE).

**Componentes:**
- `poc/cve_2026_55200_probe.c` - Verificador de aritmética
- `poc/libpwn_cve_2026_55200_server.py` - Servidor SSH malicioso
- `poc/libpwn_local_rce_harness.c` - Target vulnerable controlado
- `poc/libpwn_local_rce_exploit.py` - Driver de explotación

**Ejecución:**
```bash
# Compilar el target vulnerable
gcc -O0 -g -Wall -Wextra -o poc/libpwn_local_rce_harness poc/libpwn_local_rce_harness.c

# Ejecutar la explotación
python poc/libpwn_local_rce_exploit.py --harness ./poc/libpwn_local_rce_harness
```

### c-ares TCP UAF - Use-After-Free

Una vulnerabilidad crítica de use-after-free en la resolución DNS de c-ares que puede llevar a RCE.

**Componentes:**
- `poc/cares_tcp_uaf_calc_poc.c` - Harness de prueba autónomo
- `scripts/build_from_checkout.sh` - Constructor desde checkout
- `scripts/run_until_hit.sh` - Ejecutor con reintentos
- `evidence/` - Transcripts de GDB y verificación

**Ejecución:**
```bash
# Compilar desde checkout de c-ares
./scripts/build_from_checkout.sh /ruta/a/cares/checkout

# Ejecutar hasta obtener hit
./scripts/run_until_hit.sh
```

### Firefox Smart Window - Exfiltración de URLs Privadas

Una vulnerabilidad en Firefox Smart Window que permite exfiltrar URLs privadas de pestañas del navegador.

**Componentes:**
- `poc/smartwindow_poc_server.js` - Servidor web malicioso
- `package.json` - Configuración de proyecto Node.js

**Ejecución:**
```bash
npm install
npm run poc
```

Luego configura Firefox Smart Window para usar `http://127.0.0.1:8765` como endpoint personalizado.

### Ghidra 12.1.2 - RCE

Múltiples formas de lograr ejecución remota de código en Ghidra 12.1.2.

**Componentes:**
- `pocs/SevenZipReachabilityProbe.java` - Prueba de alcanzabilidad
- `docs/` - Documentación de vulnerabilidad
- `evidence/` - Pruebas de ejecución

## 🎯 Categorías de Vulnerabilidades

### Ejecución Remota de Código (RCE)
- libssh2-cve-2026-55200
- c-ares-tcp-uaf
- ffmpeg-rasc-dlta
- floci-apigateway-vtl
- ghidra-12.1.2
- gitea-act-runner-container-options
- gogs-admin-csrf-git-hook
- imagemagick-gs-delegate-hijack
- ladybird-wasm-esm-host-function
- openvpn-connect-echo-script-ace
- php857-streambucket-soap
- redis-vset-duplicate-hnsw-id

### Bypass de Autenticación
- discourse-scoped-api-key-preauth-bypass
- flowise-mcp-env-case-bypass
- nextcloud-federated-share-bearer-token

### Escalada de Privilegios
- anydesk-printer-com-impersonation
- mybb-limited-acp-to-admin
- systeminformer-phsvc-trusted-host-lpe
- rustdesk-session-permission

### Ataques de Inyección
- curl-smtp-expn-recipient-crlf-injection
- gitea-act-runner-container-options
- gogs-admin-csrf-git-hook

### Robo de Datos
- firefox-smartwindow-private-url-exfil

### Negación de Servicio (DOS)
- nghttp2-nghttpx-upgrade-queue-poison
- vlc-vp9-reschange-crash

### Desbordamientos de Buffer
- nmap-ipv6-extlen-wrap
- objdump-dlx-calc
- libarchive-zip-debuginfod-size-boundary

### XSS / CSRF
- lunar-modrinth-chain
- gogs-admin-csrf-git-hook
- floci-apigateway-vtl

## 🔍 Metodología de Investigación

Este repositorio fue compilado utilizando:

1. **Fuzzing Automatizado** - Identificación inicial de anomalías
2. **Análisis Manual** - Revisión humana experta de cada hallazgo
3. **Desarrollo de PoC** - Escritura meticulos de pruebas de concepto
4. **Validación** - Múltiples verificaciones independientes
5. **Documentación** - Explicaciones técnicas detalladas de cada vulnerabilidad

## ⚠️ Advertencia Legal

### Uso Responsable

**BAJO NINGUNA CIRCUNSTANCIA uses el material en este repositorio de manera maliciosa.**

Este es un proyecto de investigación de vulnerabilidades de divulgación responsable, de buena fe, destinado a motivar y educar a más personas interesadas en explorar esta área de la ciberseguridad.

**El ciberdelito es inaceptable.**

Usa este material solo en:
- ✅ Sistemas locales que controles
- ✅ Laboratorios de investigación autorizados
- ✅ Ambientes de prueba explícitamente autorizados
- ✅ Tu propio hardware y software

### Exclusión de Responsabilidad

El autor de este repositorio no es responsable por:
- Daño no autorizado a sistemas
- Acceso no autorizado a información
- Violación de leyes locales o internacionales
- Mal uso de este material

El usuario es **enteramente responsable** de cumplir con todas las leyes aplicables.

## 📞 Contacto y Colaboración

Si deseas colaborar o discutir con el investigador:
- 📱 Contacta en Discord: `@ashdfrkl`
- 💬 Únete al servidor Discord: https://discord.gg/WytKH65ZR

## 🙏 Agradecimientos

Este proyecto refleja años de investigación y desarrollo de metodologías de fuzzing, incluyendo:
- Publicación de múltiples papers sobre fuzzing
- Creación de herramientas especializadas de fuzzing
- Colaboración con la comunidad de seguridad

Agradecimientos especiales a la comunidad de investigadores de seguridad.

## 📜 Licencia

La mayoría de los PoCs individuales incluyen sus propias licencias. Revisa cada carpeta para detalles específicos de licencia.

## 📊 Estadísticas del Repositorio

- **Total de CVEs descubiertos**: 12+
- **Carpetas de PoC**: 35+
- **Archivos de evidencia**: 100+
- **Líneas de código**: 50,000+
- **Lenguajes soportados**: Python, C, JavaScript, Rust, Shell, HTML, Java

## 🔗 Enlaces Relacionados

- [Servidor Discord de Investigación](https://discord.gg/WytKH65ZR)
- [Repositorio Principal](https://github.com/bikini/exploitarium)
- [CVE Database](https://cve.mitre.org/)

---

**Última actualización**: 3 de julio de 2026

**Estado**: Repositorio activo con nuevas adiciones frecuentes

Este README en español proporciona una guía completa para entender, navegar y trabajar con el repositorio Exploitarium. Cada PoC individual contiene instrucciones más específicas en su respectivo archivo README.
