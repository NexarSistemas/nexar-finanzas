# Changelog — Nexar Finanzas

Todos los cambios notables de este proyecto se documentan aquí.
Formato basado en [Keep a Changelog](https://keepachangelog.com/es/1.0.0/).
Se utiliza [Versionado Semántico](https://semver.org/lang/es/).

---
## [Unreleased]

## [1.15.2] - 2026-12-22

### Corregido
- El arranque de escritorio genera y conserva una SECRET_KEY local por instalación; el modo servidor mantiene la configuración explícita.
- Se elimina la distribución de claves compartidas en los paquetes de escritorio.


## [1.15.1] - 2026-12-05

### Corregido
- Los respaldos SQLite incluyen los movimientos confirmados que todavía están en el WAL (#94).
- El rendimiento de inversiones se muestra como no disponible cuando el costo y la cotización usan monedas distintas y no hay una conversión aplicable. Los totales de valoración incompletos se indican como parciales (#95).
- El asistente de IA recupera los presupuestos del mes actual y sus gastos por categoría sin errores de consulta (#96).

## [1.15.0] - 2026-08-12

### Agregado
- Preferencia independiente para recibir ofertas y novedades, disponible desde
  la activación/configuración inicial y Mi plan para usuarios existentes.
- Sincronización de la preferencia con el backend compartido mediante
  confirmación por email.

### Corregido
- El estado `DEMO` no genera solicitudes de licencia incorrectas al guardar la
  preferencia de novedades.

### Sin cambios funcionales
- No cambian las licencias existentes ni los flujos comerciales vigentes.

## [1.14.0] - 2026-08-08

### Agregado
- La pantalla Transferencias muestra el historial de transferencias entre
  cuentas.
- Build no firmado de macOS con aplicación `.app`, archivo `.zip` e imagen
  `.dmg` generados con PyInstaller y herramientas nativas de macOS.
- Monitoreo opcional de errores no controlados mediante Sentry, habilitado con
  `SENTRY_DSN` y configurable por entorno mediante `NEXAR_ENV`.
- La integración utiliza únicamente Error Monitoring, no recopila PII por
  defecto y excluye datos de solicitudes, formularios, cookies, usuarios,
  logging, tracing, profiling, breadcrumbs y variables locales.

### Cambiado
- Se normalizan los nombres públicos de los paquetes de Release para permitir
  enlaces estables a la última versión.
- Los builds de Linux, Windows y macOS se publican como GitHub Actions Artifacts
  durante 14 días en ejecuciones internas, manuales y pushes a `main`.
- El build macOS MVP se fija a un runner Intel y valida que la aplicación
  resultante sea exclusivamente `x86_64`.
- Las GitHub Releases se crean exclusivamente al publicar un tag SemVer que
  coincida con `VERSION` y tenga entrada en este changelog.

### Corregido
- La migracion del cache reconoce `NEXAR_LICENSES_CACHE_FILE` y
  `NEXAR_CACHE_FILE` solo como origen legacy.

## [1.13.2] - 2026-07-24

### Corregido
- Se corrige el `PermissionError` al validar licencias desde instalaciones Linux
  de solo lectura, como `/opt/NexarFinanzas`.
- El caché de licencias se guarda en el directorio de datos escribible del
  usuario con rutas nativas para Windows, Linux y macOS.
- La migración del caché relativo legacy valida el JSON, no sobrescribe un caché
  nuevo y evita mezclar datos de Nexar Comercio/Tienda.
- La escritura del caché usa un archivo temporal y reemplazo atómico para no
  dejar JSON parcial.

### Sin cambios funcionales
- No cambian las reglas comerciales, la duración, los planes ni los estados de
  licencia `DEMO`, `BASICA`, `PRO` y `FULL`.

## [1.13.1] - 2026-07-18

### Corregido
- Se corrige el arranque nativo de Nexar Finanzas en Ubuntu/Debian mediante
  backend Qt/PySide6.
- El arranque nativo Linux usa explicitamente el backend Qt/PySide6 de
  pywebview, evitando la inicializacion GTK que fallaba con Pango/Fontconfig en
  Ubuntu/Debian.

### Cambiado
- El build Linux empaqueta PySide6/Qt WebEngine y deja de declarar
  GTK/PyGObject/WebKitGTK como dependencias principales del `.deb`.
- El workflow permite construir artefactos desde PR/manual sin publicar release;
  la publicacion queda restringida a push en `main`.

---
## [1.13.0] - 2026-07-14

### Corregido
- La dependencia privada `nexar_licencias` deja de instalarse desde
  `requirements.txt`, evitando que instalaciones locales, `iniciar.sh` e
  `iniciar.bat` requieran acceso SSH al repositorio privado.

### Cambiado
- Se agrega `requirements-build.txt` para empaquetado: reutiliza
  `requirements.txt` y fija `nexar-licencias` a `v1.2.0` mediante Git SSH.
- Los builds Windows y Linux instalan `requirements-build.txt` antes de
  ejecutar PyInstaller, por lo que el SDK sigue viajando dentro de `.exe`,
  portable y `.deb`.
- GitHub Actions valida explícitamente el secreto
  `NEXAR_LICENCIAS_DEPLOY_KEY`, que debe contener la clave privada de una Deploy
  Key de solo lectura configurada en `rolojnb/nexar_licencias`.

### Documentado
- La política de actualización queda formalizada: nueva release del SDK ->
  actualizar `requirements-build.txt` -> ejecutar tests -> generar builds ->
  publicar una nueva versión de Nexar Finanzas.
- Se mantiene documentado que el Issue #63 sigue abierto: la protección local de
  DEMO cubre borrado de SQLite, cambio de carpeta y reinstalación en el mismo
  usuario; cambio de usuario y reinstalación completa del sistema operativo
  requieren registro remoto de DEMO por HWID/producto.

---
## [1.12.2] - 2026-06-30

### Changed
- La pantalla `Mi plan` queda mas limpia y consistente: el ID completo solo se muestra en su tarjeta dedicada, el resumen lateral evita duplicar `Plan` y `Plan efectivo` cuando coinciden, y se mantienen las acciones manuales de activacion, refresh y solicitud sin agregar checkout.

---
## [1.12.1] - 2026-06-29

### Corregido
- El build Windows vuelve a incluir `services.py` y el paquete `services/` completo dentro de `_internal`, evitando el fallo de arranque por `FileNotFoundError` en instalaciones desde `v1.12.0`.

### Técnico
- PyInstaller declara `services` como paquete completo con submódulos y valida post-build la presencia de `services.py`, `services/__init__.py` y `services/financial_health.py`.
- El workflow de build toma la versión desde `VERSION` como fuente principal para evitar desajustes durante releases.

---
## [1.12.0] - 2026-06-29

### Agregado
- Salud Financiera Fase 1 con cálculo local y vista dedicada.
- Indicadores de ingresos, gastos, balance, ahorro y tasa de ahorro en Reportes.

### Cambiado
- Reportes mensuales con lectura más clara del período y comparación entre ingresos y gastos.

### Técnico
- Aislamiento de tests del estado real de demo/licencia local mediante `NEXAR_TESTING`.
- Compatibilidad de la suite de tests con Windows/Python 3.14 usando directorios temporales controlados en el repo.
- Validación local de `py_compile` y 31 tests OK antes del release.

---
## [1.11.0] - 2026-06-28

### Agregado
- Soporte de descubierto en cuentas bancarias.
- Configuración de límite de descubierto autorizado.
- Saldo inicial negativo permitido para bancos con descubierto habilitado.
- Validaciones para impedir movimientos que superen el límite autorizado.
- Indicadores visuales de uso de descubierto.
- Alertas por uso alto del descubierto.
- Resumen financiero en Reportes con saldo neto, fondos positivos, descubierto utilizado y margen disponible.
- Tabla de cuentas actualmente en descubierto.

### Cambiado
- La pantalla Cuentas conserva sólo información específica por cuenta.
- El resumen global de descubierto se concentra en Reportes.

### Técnico
- Nuevas pruebas de descubierto bancario.
- Migración de datos para columnas de descubierto en cuentas.
- Exclusión de artefactos SQLite `*.db-shm` y `*.db-wal`.

---
## [2026-05-25] - Documentación de licencias al día

### Changed
- README actualizado para reflejar el estado real de licencias: planes DEMO, BASICA, PRO y FULL, capacidades vigentes y regla correcta de vencimiento.
- Se corrigió la documentación de `demo_limits.py` para describir el soporte actual de FULL y las capacidades expuestas por plan.
- La tabla de planes ya no indica la regla obsoleta que exigía BASICA previa para activar un plan mensual.
- Se aclaró en la documentación que PRO y FULL permiten actualizaciones y que, al vencer, solo regresan a BASICA si el usuario ya la tenía activada; en caso contrario quedan en DEMO_EXPIRED.

### Added
- Contexto técnico nuevo en `docs/ai/AI_CONTEXT.md` para futuras fases de trabajo con Codex.
- Documento `docs/ai/LICENCIAS_ESTADO_ACTUAL.md` con normalización de planes, flujos válidos, backend Supabase + SDK y funciones sensibles.
- Hoja de ruta en `docs/ai/ROADMAP.md` y prompt operativo en `docs/ai/PROMPTS_CODEX.md`.

### Documented
- Queda asentado el estado mergeado de los PRs recientes sobre licencias:
  activación mensual sin BASICA previa, separación explícita de PRO/FULL,
  límites FULL en `demo_limits.py`, tests para DEMO/BASICA/PRO/FULL y UI de
  licencias mostrando FULL como plan independiente.

---
## [1.10.16] - 2026-04-23

### Changed
- La app ya no muestra la ventana inicial para elegir entre demo o activacion cuando no hay licencia activa.
- La ventana nativa de Nexar Finanzas ahora inicia maximizada, alineada con Nexar Tienda y Nexar Almacen.

---

## [1.10.15] - 2026-04-23

### Changed
- La configuracion inicial, cambio y recuperacion de contrasena ahora comparten la politica uniforme de 6 a 12 caracteres, con mayuscula, minuscula, numero y simbolo.
- La doble verificacion de contrasena queda aplicada en todos los flujos sensibles.
- La respuesta secreta se valida y verifica con hash seguro normalizado, alineada con Nexar Tienda y Nexar Almacen.

---

## [1.10.14] - 2026-04-22

### Fixed
- El build Linux ahora incluye PyGObject/GTK en el entorno de PyInstaller para que pywebview abra en ventana nativa.
- El paquete `.deb` declara las dependencias GTK/WebKit necesarias para ejecutar pywebview en Linux.

---

## [1.10.13] - 2026-04-22

### Fixed
- El paquete `.deb` de Linux ahora instala el comando `nexarfinanzas`, el lanzador de escritorio y el icono de la aplicacion.
- El lanzador de escritorio usa el wrapper instalado para iniciar la app desde `/opt/NexarFinanzas`.
- El build Linux empaqueta `SECRET_KEY` en `.env.finanzas` para evitar fallos de arranque en la app instalada.

---

## [1.10.12] - 2026-04-22

### Added
- Actualizaciones automáticas para Plan Pro desde la última release de GitHub, con descarga de instaladores por plataforma, respaldo previo y estado de instalación.

### Changed
- La sección de actualización deja de usar paquetes ZIP manuales y dirige al flujo de releases, manteniendo el bloqueo para Plan Básico.

---

## [1.10.11] - 2026-04-22

### Fixed
- La activacion de licencias en la app instalada ya no falla si PyInstaller no carga el SDK `nexar_licencias`; ahora usa validacion online directa contra Supabase como respaldo.
- Los builds de Windows y Linux incluyen explicitamente los modulos dinamicos de licenciamiento y recolectan el SDK cuando esta disponible.

---

## [1.10.10] - 2026-04-22

### Fixed
- El build de GitHub Actions ahora empaqueta `SUPABASE_URL` y `SUPABASE_ANON_KEY` en `.env.finanzas` para que la app instalada pueda solicitar y activar licencias.
- La app carga `.env.finanzas` desde la carpeta del ejecutable o desde recursos PyInstaller, evitando depender del directorio de trabajo.

---

## [1.10.9] - 2026-04-22

### Added
- Integracion del sistema unificado de licencias Supabase + SDK `nexar_licencias` para Nexar Finanzas.
- Pantalla de activacion con solicitud de licencia, seleccion de plan y validacion online por clave.
- Ejemplo de entorno `.env.finanzas.example` para configurar validacion de licencias.

### Changed
- El identificador enviado a Nexar Admin ahora es el HWID real del producto, permitiendo activar Finanzas independientemente de Tienda o Almacen en la misma maquina.
- La persistencia local sincroniza plan, licencia y estado remoto devuelto por Supabase.

### Removed
- Flujo legacy de token/generador local de activaciones.

### Fixed
- Evita que un `NXID` de solicitud consuma el cupo de dispositivos de una licencia nueva.

---

## [1.10.8] - 2026-04-09

### Changed
- security: actualizar dependencias y unificar requerimientos

## [1.10.7] - 2026-04-08

### Changed
- Actualización de versión.

## [1.10.6] - 2026-04-07

### Added
- Sistema de alertas de vencimiento para el Plan Pro: aviso preventivo (amarillo) 5 días antes y aviso crítico (rojo) 1 día antes del vencimiento.

### Changed
- Optimización de la función `get_demo_status` para calcular y exponer días restantes de suscripción Pro a todas las plantillas.

## [1.10.5] - 2026-03-31

### Added
- Integración de SECRET_KEY mediante variables de entorno (.env y GitHub Secrets)
- Validación de variables críticas en pipeline de build

### Fixed
- Error CSRF "token missing" al cerrar la aplicación
- Problemas derivados de SECRET_KEY no configurada

### Changed
- Eliminación de SECRET_KEY hardcodeada en el código
- Refactor de configuración para entornos (desarrollo / CI / producción)
- Mejora del pipeline de releases (trazabilidad y robustez)

## [1.10.4] - 2026-03-30

### 🛠️ CI/CD
- Pipeline de release estabilizado
- Generación de SHA256 única para artefactos
- Firma GPG integrada en releases
- Upload de assets robusto y sin duplicados
- Eliminación previa de assets para evitar conflictos
- Uso de `gh cli` con uploads idempotentes (`--clobber`)
- Prevención de race conditions en releases

### 🔧 Chores
- Ajustes en `.gitignore`

### 🐛 Fixes
- Correcciones en workflows de build y release

## [1.10.3] — 2026-03-28

### Mejorado
- **Pipeline de build y release automatizado**: integración completa con GitHub Actions para generación de paquetes Linux y Windows.
- **Generación automática de SHA256** para todos los artefactos de distribución.
- **Firma digital GPG** de binarios (`.sig`) para verificación de integridad y autenticidad.
- **Release automática basada en CHANGELOG**: el sistema detecta la versión desde este archivo y genera la release en GitHub sin intervención manual.

### Técnico
- Unificación del flujo CI/CD entre Nexar Finanzas y Nexar Almacén.
- Preparación del proyecto para distribución profesional (instaladores + portable + firma).

## [1.10.2] - 2026-03-21

### Fixed
- **Sistema de actualización**: Los archivos del update ahora se escriben en `APP_DIR`
  (directorio del código) en lugar de `BASE_DIR` (directorio de datos). En instalaciones
  `.deb` estos directorios son distintos, lo que causaba que las actualizaciones no se
  aplicaran. (`routes.py` + `app.py`)
   
## [1.10.1] — 2026-03-21

### Corregido
- **Renovación Pro sin interrupciones**: el formulario para pegar el token de
  renovación ahora aparece en la pantalla de Activación cuando el Plan Pro está
  **activo**, no solo cuando ya venció. Permite al usuario renovar antes del
  vencimiento sin perder ni un día de servicio.

---

## [1.10.0] — 2026-03-20

### Agregado
- **Sistema de licencias por tiers (DEMO / BÁSICA / PRO)**: reemplazo completo del sistema binario DEMO/FULL anterior.
  - **DEMO**: 30 días desde la primera ejecución, funcionalidad casi completa con límites suaves.
  - **BÁSICA**: pago único permanente. Movimientos ilimitados, 1 cuenta por tipo, inversiones en solo lectura, hasta 3 presupuestos, reportes semanal + mensual.
  - **PRO**: suscripción mensual. Acceso completo, actualizaciones incluidas, soporte WhatsApp.
- **Activación por Token Base64 + RSA**: nuevo sistema de activación offline con firma digital RSA (PKCS1v15 + SHA256). Reemplaza los códigos HMAC anteriores para clientes nuevos.
- **Anti-reinstall (`telemetry.bin`)**: la fecha de inicio de la demo se guarda fuera de la base de datos en `~/.local/share/NexarFinanzas/telemetry.bin` (Linux) o `%APPDATA%/NexarFinanzas/telemetry.bin` (Windows). Sobrevive al borrado de la BD.
- **Detección de hardware ID (`machine_id`)**: se genera y persiste en la BD para vincular licencias al equipo.
- **Pantalla de activación rediseñada**: campo token largo (textarea), tabla comparativa de planes, botón WhatsApp con ID pre-cargado, formulario de upgrade PRO desde BÁSICA.
- **Badge de plan en navbar**: muestra DEMO (con días restantes), BÁSICA o PRO con estilos diferenciados.
- **Banner de plan en contenido**: aviso rojo para DEMO vencida, amarillo para DEMO activa con días, verde suave para BÁSICA con botón upgrade. PRO sin banner.
- **Aviso PRO vencido** en pie del sidebar con link directo a renovar.

### Modificado
- `activation.py`: soporte dual — Token Base64+RSA para clientes nuevos + HMAC legacy para códigos existentes (compatibilidad total).
- `demo_limits.py`: reescrito con `TIER_LIMITS`, `get_tier()`, `is_pro_expired()`, `get_demo_days_remaining()`, `check_tier_limit()`. API original (`check_limit`, `is_full_version`, `get_demo_status`) preservada para compatibilidad.
- `models.py`: nuevos campos `license_tier`, `license_expires_at`, `demo_install_date`, `machine_id` en `init_db()`. Anti-reinstall integrado.
- `routes.py`: enforcement de tier en cuentas (por tipo), inversiones (solo lectura en BÁSICA), presupuestos (máx 3 en BÁSICA), reportes (sin anual en BÁSICA), actualizaciones (solo PRO). Ruta `/activate` acepta tokens en cualquier estado de activación (permite upgrade BÁSICA→PRO).
- `base.html`: badge de 4 estados, candado visual en inversiones sidebar, banner diferenciado por tier.
- `requirements.txt`: agregada dependencia `cryptography>=41.0.0` para verificación RSA.

### Migración automática
- Usuarios con código HMAC activo (`version=FULL`) son migrados silenciosamente a `tier=BASICA` al primer arranque. Sin intervención del usuario.

---
---

## [1.9.2] — 2026-03-14

### Corregido
- Pantalla de activación: el ID de máquina (hardware ID) ahora se muestra correctamente en modo DEMO, con botón para copiar al portapapeles. Este dato es necesario para solicitar una licencia.

---

## [1.9.1] — 2026-03-09

### Mejorado
- Licencia MIT visible en Acerca de: sección colapsable al final de la página, sin interferir con la interfaz.

---

## [1.9.0] — 2026-03-05

### Corregido
- **Ventana en blanco al cerrar sin sesión activa**: al hacer logout y luego
  "Cerrar app", el servidor ahora se cierra correctamente sin dejar la ventana
  de pywebview colgada. Causa: `shutdown_confirm` tenía `@login_required`,
  que redirigía al login en lugar de ejecutar el cierre cuando no había sesión.
- **Cancelar en pantalla de cierre**: el botón ahora redirige al dashboard si
  hay sesión activa, o al login si el usuario ya cerró sesión.

### Mejorado
- **Aviso de costo de API de IA** (sin popup, notificación permanente):
  - En **Configuración → Inteligencia Artificial**: alerta visible antes del
    campo de clave API explicando que la obtención de la clave es gratuita
    pero el uso tiene costo a cargo del usuario, con enlace a precios.
  - En el **chat flotante (header)**: texto pequeño permanente bajo el
    subtítulo indicando "API gratuita · uso con costo (Anthropic)".
  - En la **pantalla "sin configurar"** del chat: aviso destacado antes del
    botón de configurar, explicando el modelo de costos.

### Modificado
- `routes.py`: removido `@login_required` de `shutdown_confirm`; comentario
  explicativo de la decisión de diseño.
- `templates/shutdown.html`: botón Cancelar condicional (dashboard/login
  según estado de sesión); bloque `auth_content` para acceso sin sesión.
- `templates/settings.html`: `alert-warning` de costo en sección IA.
- `templates/base.html`: aviso de costo en header del chat y en pantalla
  "sin configurar".
- `templates/help.html`: bloque v1.9.0 al tope del acordeón.
- `templates/about.html`: entrada v1.9.0 en historial.
- `app.py`, `VERSION`, `README.md`, `iniciar.bat`, `iniciar.sh`: v1.9.0.

---

## [1.8.0] — 2026-03-05

### Agregado
- **Recuperación de contraseña por pregunta secreta**: nuevo flujo de 2 pasos
  accesible desde el link "¿Olvidaste tu contraseña?" en el login.
- **Setup inicial**: ahora solicita pregunta y respuesta de seguridad al crear
  la cuenta de administrador por primera vez.
- **Configuración → Pregunta de seguridad**: sección nueva para configurar o
  cambiar la pregunta en cualquier momento (requiere contraseña actual para
  confirmar el cambio).
- Nueva ruta `GET/POST /forgot-password` con pasos: verificar respuesta → nueva
  contraseña.
- Nuevo template `forgot_password.html` con validación en tiempo real y
  botón mostrar/ocultar contraseña.
- Migración automática de base de datos: agrega columnas `recovery_question` y
  `recovery_answer_hash` a instalaciones existentes sin pérdida de datos.

### Modificado
- `models.py`: tabla `user` con nuevos campos `recovery_question` y
  `recovery_answer_hash`; migración segura con `ALTER TABLE` si la columna
  no existe.
- `routes.py`: rutas `/forgot-password`, `/setup` y `/settings` actualizadas.
- `templates/login.html`: link "¿Olvidaste tu contraseña?" debajo del botón.
- `templates/setup.html`: campos de pregunta/respuesta de seguridad.
- `templates/settings.html`: nueva tarjeta "Pregunta de seguridad".
- `templates/help.html`: bloque v1.8.0 al tope del acordeón.
- `templates/about.html`: entrada v1.8.0 en historial de versiones.
- `app.py`: `APP_VERSION` actualizado a `1.8.0`.
- `VERSION`, `README.md`, `iniciar.bat`, `iniciar.sh`: versión actualizada.

### Seguridad
- La respuesta secreta se almacena hasheada con SHA-256 (igual que la contraseña).
- La sesión de recuperación usa un token temporal en la sesión Flask, sin
  persistencia en base de datos.
- La respuesta se normaliza a minúsculas antes de hashear (no distingue
  mayúsculas/minúsculas para el usuario).

---

## [1.7.0] — 2026-03-04

### Agregado
- **Puerto dinámico**: la aplicación detecta automáticamente si el puerto 5000
  está ocupado y, en ese caso, solicita al sistema operativo un puerto libre
  alternativo. Ya no se requiere terminar procesos anteriores para poder
  iniciar la app.
- Nueva función interna `_encontrar_puerto(preferido)` en `app.py` que
  centraliza toda la lógica de selección de puerto.
- El banner de inicio ahora muestra el puerto real utilizado e informa si fue
  asignado automáticamente.

### Eliminado
- Función `_liberar_puerto()`: ya no es necesario matar procesos para liberar
  el puerto 5000; la lógica de fallback dinámico la reemplaza por completo.

### Modificado
- `app.py`: `APP_VERSION` actualizado a `1.7.0`.
- `iniciar.bat` / `iniciar.sh`: referencias de versión actualizadas a `1.7.0`.
- `README.md`: encabezado de versión actualizado a `1.7.0`.
- `VERSION`: actualizado a `1.7.0`.

---

## [1.6.0] — (versión anterior)

Versión inicial documentada. Puerto fijo 5000 con función `_liberar_puerto()`
para terminar procesos que lo tuvieran ocupado.
