# Portal de inspección de daños post-sismo · Edificio KOA Apartamentos

Portal privado para que el ingeniero inspector registre, elemento por elemento, los daños del sismo del 10 de agosto de 2026 en áreas comunes, fachadas (por fuera, piso por piso), los dos muros de cada uno de los 130 apartamentos que lindan con zonas comunes, 2 locales y 9 depósitos. Al final genera el informe técnico y el cuadro de cantidades para que los contratistas coticen.

## Arquitectura

- **Servidor (`server.js`)** en el VPS de exe.dev: usuarios con rol (administrador / inspector), acceso con usuario y contraseña, registros, fotos, cierre de la inspección y auditoría. Todo queda en la carpeta `data/`.
- **Página (`index.html`)**: se abre desde GitHub Pages (`https://fabig76.github.io/koa-inspeccion-sismo/`) o directamente desde el servidor. Cada registro y foto se envía al servidor en el momento; si no hay señal, queda en cola en el dispositivo y se envía al recuperarla. El administrador ve los cambios en segundos.
- `config.js` indica a la página de GitHub Pages dónde está el servidor.

## Instalación en exe.dev (una sola vez)

Desde tu computador:

```bash
ssh exe.dev new                                   # crea la máquina; anota el nombre, p. ej. koa-sismo
ssh koa-sismo.exe.xyz                             # entra a la máquina
git clone https://github.com/Fabig76/koa-inspeccion-sismo.git koa && cd koa
KOA_ADMIN='fabig76:TU_CONTRASEÑA' ORIGENES='https://fabig76.github.io' nohup node server.js > portal.log 2>&1 &
exit
ssh exe.dev share set-public koa-sismo            # el portal ya pide usuario y contraseña
```

El portal queda en `https://koa-sismo.exe.xyz/`. Entra con el usuario administrador y crea al ingeniero en **Administración → Usuarios y acceso**.

Dirección oficial: `https://inspeccion.bytracking.net` (CNAME a `koa-sismo.exe.xyz`, registrado en exe.dev; máquina pública). La copia de GitHub Pages apunta a ese dominio (archivo `config.js`). La máquina `koa-sismo` se creó el 14/11/2026 y corre como servicio `koa` (systemd).

### Arranque automático al reiniciar la máquina

```bash
sudo tee /etc/systemd/system/koa.service >/dev/null <<'EOF'
[Unit]
Description=Portal KOA
After=network.target
[Service]
WorkingDirectory=/home/exedev/koa
Environment=PORT=8000
Environment=ORIGENES=https://fabig76.github.io
ExecStart=/usr/bin/node server.js
Restart=always
User=exedev
[Install]
WantedBy=multi-user.target
EOF
sudo systemctl daemon-reload && sudo systemctl enable --now koa
```
(Ajusta `WorkingDirectory` y `User` con `pwd` y `whoami`.)

### Mantenimiento

```bash
cd ~/koa && git pull && sudo systemctl restart koa     # actualizar el portal
node server.js usuarios                                 # listar usuarios
node server.js usuario fabig76 'NuevaContraseña' admin  # cambiar contraseña desde consola
scp -r koa-sismo.exe.xyz:koa/data ./respaldo-koa         # copiar todos los datos y fotos a tu computador
```

## Respaldo diario a Google Drive

`respaldo.js` corre cada noche (2:30 a. m., hora de Colombia) desde `/etc/cron.d/koa-respaldo`. Sube a la carpeta de Drive indicada una copia fechada de los datos (`koa-inspeccion/koa-AAAA-MM-DD.json`) y solo las fotos nuevas (`koa-inspeccion/fotos/`). No borra nada. El resultado queda en `respaldo.log`.

El destino se configura en `/etc/koa-respaldo.env` con `DRIVE_WEBHOOK`, la dirección `/exec` del receptor `respaldo-drive.gs` implementado como aplicación web de Apps Script en la cuenta de Google de destino (guarda en la carpeta "Respaldos portal KOA"). No requiere llaves. Para verificar: `set -a; . /etc/koa-respaldo.env; node respaldo.js --prueba`.

## Roles

| | Administrador | Inspector (ingeniero) | Captura de fachada | Consulta |
|---|---|---|---|---|
| Ver secciones, daños y fotos | ✅ | ✅ | solo fachadas | ✅ |
| Inspeccionar y registrar | ✅ | ✅ sus registros y los de captura | ✅ solo fichas de fachada | — |
| Clasificar daños levantados en fachada | ✅ | ✅ | — | — |
| Usuarios, cierre de la inspección | ✅ | — | — | — |
| Ver versiones anteriores de un registro | ✅ | — | — | — |
| Informe y cuadro de cantidades (CSV) | ✅ | ✅ | — | ✅ |
| Borrar datos del servidor | nadie | nadie | nadie | nadie |

El servidor aplica estas reglas; la página solo las refleja. Una ficha de fachada que el ingeniero ya revisó queda en solo lectura para el usuario de captura.

## Fachadas: levantamiento por apartamentos (versión 4)

- Cada cara (`F1`…`F7`) se dibuja como un alzado: un recuadro por apartamento con sus ventanas, ventanales y balcón, las franjas azules y las dilataciones dobles de cada placa. Son **205 fichas**: remate de cada cara, cara exterior de cada apartamento (`F1-A1102`), franjas azules de arriba abajo (`F1-FR1`), tramos de primer piso (`F1-T1`), sótano (`F2-S1`) y los tramos del frente del local y la terraza (`F7-T1`…`T7`). Detalle en `SPEC-v4-fachada-por-apartamentos.md`.
- Cada daño se ubica en una **parte** de la ficha (muro, ventana 1…n, ventanal con baranda, balcón · antepecho, balcón · borde inferior, dilatación superior; en las franjas, el piso). El código del daño, p. ej. `F1-A1102-D1`, se marca con tiza y queda estampado en las fotos.
- En F2, entre el muro azul del 06 y el volumen del 07, la ficha `F2-FR2` es un **vacío con vigas** (una viga por placa, de piso 2 a piso 11, y la rejilla del jardín seco en piso 1); sus partes son las vigas, el muro del fondo, los costados y la rejilla.
- La distribución de cada cara está en `FACH_DEF` (index.html), tomada de los planos de la licencia; **Administración → Fachadas** la muestra en modo lectura.
- **Modo descenso** (botón `02 ▼` sobre cada línea de apartamentos): pantalla de botones grandes para el técnico. Por cada ficha: *Sin daño* (foto), *Hay daño* (parte, daño típico, foto general, foto de detalle con regla, medidas, nota de voz) o *No se pudo revisar*.
- El ingeniero ve las fichas levantadas en **Por clasificar** y completa severidad, atribución, reparación, cantidad y comentario.

## Propietarios: fotos de los apartamentos

- Dirección: la del portal con `?propietarios` al final. El propietario entra con el **número de su apartamento y el correo registrado** en la administración (sin usuario ni contraseña del portal) y solo ve una página para enviar fotos de los dos muros de su apartamento: elige el muro en el modelo 3D, sube las fotos, describe lo que muestran, deja su nombre y autoriza su uso. No califica nada y no ve el portal, otros apartamentos ni el informe.
- **Administración → Propietarios**: carga la lista de correos (CSV o filas pegadas de Excel: apartamento; correo; segundo correo; nombre), permite corregir el correo de un apartamento o desactivar su acceso, y da el enlace y un mensaje listo para enviar. Al cambiar un correo, la sesión anterior deja de servir.
- **El ingeniero** ve esas fotos en la ficha de cada apartamento («Fotos del propietario»), con quién las envió y cuándo, y puede marcarlas como vistas o descartarlas. La lista de apartamentos marca los que tienen fotos y permite filtrarlos.
- Los aportes quedan **aparte de la inspección** (`data/aportes.json`, `data/aportes/`, correos en `data/propietarios.json`): no crean registros, no cambian el avance ni entran al informe. Entran en la copia de seguridad a Drive.
- Límites: 3 fotos por muro (6 por apartamento), bloqueo de 10 minutos tras 5 intentos fallidos, sesión de 12 horas; con la inspección cerrada no se reciben más fotos. Los correos de los propietarios no se guardan en este repositorio.
- Pruebas: `python3 pruebas/test_v4_propietarios.py` (después de `test_v3_servidor.py`).

## Modelo 3D de la pantalla de inicio

- Muestra el edificio con sus fachadas (misma distribución de `FACH_DEF`), los colores reales (azul en franjas y muros ciegos, balcones amarillos), calles, andenes, rampas y las puertas vehiculares de los sótanos −1 (cara oriental, ejes C–D) y −2 (testero norte, ejes 7–8), tomadas de las plantas de la licencia.
- **Avance:** el recuadro de cada apartamento se pinta sobre la fachada según el estado de su ficha, y una línea de color marca el avance general de cada piso. Tiene tres vistas: **Edificio original** (sin resultados de inspección, para comparar), **Con revisiones** y **Avance por piso**, con su leyenda y la tabla de porcentajes.
- El terreno, los árboles y los anchos de vía son una ambientación aproximada.
- El informe se puede generar por partes (una fachada a la vez) e incluye el **plano de daños** de cada fachada.

## Garantías de los datos

- **Versiones en el servidor** (`data/versiones.ndjson`): antes de reemplazar un registro, el servidor guarda la versión anterior completa si se quitó algo, si cambió de autor o cada 2 minutos de edición.
- **Numeración fija de fotos** (`data/fotos.json`): el número F‑0001… se asigna al llegar la foto y no cambia.
- **Control de cambios por revisión** del servidor, sin depender del reloj del celular.
- **Sin señal**: el portal abre (`sw.js`), guarda en el dispositivo y envía al recuperar la conexión. Si una foto pendiente se pierde antes de llegar, el elemento queda marcado y no se da por completo.
- **Respaldo**: `respaldo.js` deja su resultado en `data/respaldo-estado.json` y Administración avisa si falló o lleva más de 36 horas sin correr. Las notas de voz van a la carpeta `datos` de Drive con el prefijo `audio-`.

## Archivos

| Archivo | Para qué sirve |
|---|---|
| `index.html` | El portal (interfaz, modelos 3D, inspección, modo descenso, informe) |
| `server.js` | Servidor (Node 18+, sin dependencias) |
| `sw.js`, `manifest.webmanifest`, `icono*.png` | Aplicación instalable y apertura sin señal |
| `config.js` | Dirección del servidor para la copia de GitHub Pages |
| `respaldo.js`, `respaldo-drive.gs` | Respaldo diario a Google Drive |
| `vendor/` | Librería 3D (Three.js, MIT) incluida |
| `presentacion/` | Presentación al Consejo |
| `SPEC-v3-fachadas.md` | Especificación de la versión 3 |
| `pruebas/` | `test_v3_servidor.py` (API) y `test_v3_portal.py` (portal, con Playwright) |
| `legacy/` | Versión anterior |

## Pruebas locales

```bash
rm -rf /tmp/koadata; KOA_ADMIN='admin1:AdminPrueba123' PORT=8123 DATA_DIR=/tmp/koadata node server.js &
python3 pruebas/test_v3_servidor.py && python3 pruebas/test_v3_portal.py
```

## Procedimiento de reparación (fijo por actividad)

Cada reparación recomendada (R01 a R23) tiene un procedimiento fijo con sus pasos y su justificación (`PROC` en `index.html`), aprobado por la administración el 29 de diciembre de 2026. El informe muestra siempre el procedimiento de la reparación elegida; el ingeniero solo escribe el comentario técnico. En R99 el procedimiento lo escribe el ingeniero. Si un registro antiguo tenía un texto escrito a mano en ese campo, se conserva y sale en el informe como «Nota del ingeniero». El cambio no modifica los datos guardados.
