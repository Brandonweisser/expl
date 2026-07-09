# Guia Rapida: Que PoCs de este repo sirven en Kali

Esta tabla es orientativa para laboratorio. La idea no es ejecutar nada contra sistemas reales, sino decidir que carpeta probar en Kali y cual dejar para otra VM.

## Leyenda

- Kali directo: el PoC suele correr bien en Kali con las dependencias que pide su README.
- Kali + servicio/VM: Kali te sirve como cliente o como host de laboratorio, pero el objetivo puede ser otra VM o un servicio adicional.
- Windows: mejor probarlo en una VM Windows.

| Carpeta | Entorno recomendado | Como suele correr | Nota corta |
| --- | --- | --- | --- |
| 7zip-rar5-motw-chain-poc | Windows | Archivo / PoC de escritorio | Depende de comportamiento de Windows y 7-Zip. |
| anydesk-printer-com-impersonation-poc | Windows | PoC de escritorio | Muy orientado a Windows. |
| c-ares-tcp-uaf-calc-poc | Kali directo | Build C + loopback | Linux o WSL, muy buen candidato para Kali. |
| curl-smtp-expn-recipient-crlf-injection | Kali directo | Script Python | Suele ser sencillo de correr en Linux. |
| discourse-scoped-api-key-preauth-bypass | Kali + servicio/VM | PoC web / script | Mejor si tienes un servicio de prueba dedicado. |
| docker-cp-copyout-destination-escape | Kali directo | Docker / shell | Encaja bien en Kali si tienes Docker instalado. |
| ffmpeg-rasc-dlta-calc-poc | Kali directo | Build C + harness | Linux o WSL, muy util para laboratorio. |
| firefox-smartwindow-private-url-exfil-poc | Kali + servicio/VM | Node.js / navegador | Requiere navegador y un entorno de prueba. |
| floci-apigateway-vtl-rce-poc | Kali + servicio/VM | Script Python | Mejor como PoC de laboratorio aislado. |
| flowise-mcp-env-case-bypass-poc | Kali directo | Node.js | Bueno si tienes Node y proyecto local. |
| ghidra-12.1.2-rce-ace-calc-poc | Kali + servicio/VM | Java / docs / harness | Mejor para analisis y reproduccion controlada. |
| gitea-act-runner-container-options-poc | Kali directo | Docker / Python | Kali funciona bien si tienes Docker. |
| gogs-admin-csrf-git-hook-rce-poc | Kali + servicio/VM | Web app / script | Normalmente requiere instancia de prueba. |
| imagemagick-gs-delegate-hijack-poc | Kali directo | Python / ImageMagick | Muy viable en Linux con ImageMagick y Ghostscript. |
| ladybird-wasm-esm-host-function-rce-poc | Kali directo | HTML / JavaScript | Bastante portable. |
| libarchive-zip-debuginfod-size-boundary | Kali directo | Shell / Python / system tools | Muy bueno para un entorno Linux. |
| libssh2-cve-2026-55200-poc | Kali directo | C + build scripts | Linux or WSL, encaja bien en Kali. |
| libssh2-publickey-list-calc-poc | Kali directo | C / Rust / scripts | Suele ser mas comodo en Linux. |
| lunar-modrinth-chain-poc | Kali directo | Node.js | Portable si tienes Node y navegador. |
| mybb-limited-acp-to-admin | Kali + servicio/VM | PHP / web app | Mejor con stack web local o Docker. |
| nextcloud-federated-share-bearer-token-poc | Kali + servicio/VM | PHP / web app | Ideal con Nextcloud de laboratorio. |
| nextjs-unstable-cache-object-argument-collision | Kali directo | Node.js | Muy portable; buen candidato para Kali. |
| nghttp2-nghttpx-upgrade-queue-poison-poc | Kali directo | C / build scripts | Linux, red y compilacion. |
| nmap-ipv6-extlen-wrap-poc | Kali directo | C++ / build local | Excelente para Kali. |
| nodebb-activitypub-attributedto-local-uid-spoof-poc | Kali directo | Node.js | Suele correr bien con Node en Linux. |
| objdump-dlx-calc-poc | Kali directo | C / binutils build | Linux es el entorno natural. |
| openvpn-connect-echo-script-ace-poc | Windows | PoC de cliente/desktop | En general es el mas Windows-specific. |
| php857-streambucket-soap-rce-rpoc | Kali + servicio/VM | PHP / local server | Muy util con PHP local o Docker. |
| pillow-imagecms-output-mode-oob-poc | Kali directo | Python | Muy facil de probar en Linux. |
| qemu-cxl-type3-mailbox-escape-poc | Kali directo | QEMU / C | Mejor si tienes una VM Linux potente. |
| redis-vset-duplicate-hnsw-id-rce-poc | Kali + servicio/VM | Redis / scripts | Necesita instancia de Redis controlada. |
| rustdesk-session-permission-pocs | Kali + servicio/VM | Rust / GUI app | Puede variar segun plataforma y version. |
| systeminformer-phsvc-trusted-host-lpe-poc | Windows | PoC de sistema | Claramente Windows. |
| vlc-vp9-reschange-crash-poc | Windows | Python / media file | El README original apunta a Windows. |

## Orden sugerido para primera practica en Kali

Si quieres empezar por los mas faciles y utiles para clase, yo iria en este orden:

1. `nmap-ipv6-extlen-wrap-poc`
2. `c-ares-tcp-uaf-calc-poc`
3. `nextjs-unstable-cache-object-argument-collision`
4. `curl-smtp-expn-recipient-crlf-injection`
5. `pillow-imagecms-output-mode-oob-poc`
6. `libarchive-zip-debuginfod-size-boundary`

## Regla rapida

- Si el README habla de Linux, WSL, Docker, C, Python o Node, Kali suele servir.
- Si habla de Windows, 7-Zip, AnyDesk, System Informer o VLC Windows, mejor otra VM.
- Si habla de una aplicacion web, Kali te sirve muy bien como cliente o como host de pruebas.

## Recomendacion de laboratorio

Para clase, usa Kali como maquina de ataque/prueba y una VM aparte como objetivo. Eso te permite repetir PoCs, guardar logs y volver atras con snapshots.
