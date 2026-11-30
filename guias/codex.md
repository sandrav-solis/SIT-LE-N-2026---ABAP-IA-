# Conecta Codex con SAP

Guía paso a paso · SAP Inside Track México · León 2026

[⬅️ Volver al inicio](../README.md)

| Paso | Qué haces |
|---|---|
| [1. Prerrequisitos](#paso-1-prerrequisitos) | VS Code, Codex y un sistema ABAP compatible |
| [2. Cuenta SAP BTP Trial](#paso-2-crea-tu-cuenta-sap-btp-trial) | Registro en sap.com y alta del trial |
| [3. Ambiente ABAP Cloud](#paso-3-crea-tu-ambiente-abap-cloud) | Booster *Prepare an Account for ABAP Trial* |
| [4. ADT en VS Code](#paso-4-conecta-vs-code-a-tu-sistema) | Extensión de SAP y conexión al sistema |
| [5. Codex](#paso-5-prepara-codex) | Instalación e inicio de sesión |
| [6. MCP de SAP](#paso-6-conecta-el-mcp-de-sap) | Activar el ADT MCP Server y conectarlo |
| [7. Reglas](#paso-7-dale-tus-reglas) | `AGENTS.md` con nomenclatura y reglas |

> 💡 SAP marca el ADT MCP Server como **experimental**: úsalo en desarrollo o trial. Las reglas de cada IA son independientes.

## Paso 1. Prerrequisitos

- [Visual Studio Code](https://code.visualstudio.com/) en una versión estable reciente.
- Cuenta de **ChatGPT con acceso a Codex** (revisa que tu plan lo incluya).
- Extensión **Codex** de OpenAI ([openai.chatgpt](https://marketplace.visualstudio.com/items?itemName=openai.chatgpt)).
- **Python 3** en el PATH: ejecuta el puente que conecta Codex con el MCP de SAP (solo biblioteca estándar).
- Extensión **ABAP Development Tools** de SAP ([SAPSE.adt-vscode](https://marketplace.visualstudio.com/items?itemName=SAPSE.adt-vscode)), que incluye el ADT MCP Server.
- Usuario ABAP con autorizaciones de desarrollo.
- Un sistema compatible: **SAP BTP ABAP environment**, **SAP S/4HANA Cloud** o **SAP S/4HANA 2025 o superior**. Si no tienes uno, sigue los pasos 2 y 3.

| Conexión | Sistema |
|---|---|
| **HTTP** | BTP ABAP environment y S/4HANA Cloud Public Edition |
| **RFC** (vía SAP Logon) | S/4HANA on-premise y Private Edition |

## Paso 2. Crea tu cuenta SAP BTP Trial

> ¿Ya tienes un sistema ABAP compatible? Salta al [paso 4](#paso-4-conecta-vs-code-a-tu-sistema).

### 2.1 Regístrate en sap.com

📖 Tutorial: [Get an Account on SAP BTP Trial](https://developers.sap.com/tutorials/hcp-create-trial-account.html) (15 min)

1. Entra a <https://www.sap.com> y da clic en **Log On** (ícono arriba a la derecha).
2. Si ya tienes cuenta SAP (P, S, C, D o I), inicia sesión. Si no, elige **Register**, llena el formulario y da **Submit**.
3. Revisa tu correo y activa la cuenta con el botón **Click to activate your account**.

<img src="../img/sap-registro.png" alt="Formulario de registro" width="640">

*Formulario de registro · Imagen: SAP Developers, Get an Account on SAP BTP Trial (CC BY 4.0)*

<img src="../img/sap-activacion.png" alt="Activación desde el correo" width="420">

*Activación desde el correo · Imagen: SAP Developers, Get an Account on SAP BTP Trial (CC BY 4.0)*

### 2.2 Crea tu cuenta trial

1. Abre [SAP BTP Trial](https://www.sap.com/products/technology-platform/trial.html) y elige **Try Now**.
2. Elige la región y da **Create Account**. Revisa antes que ofrezca ABAP environment en [SAP Discovery Center](https://discovery-center.cloud.sap/serviceCatalog/abap-environment?region=all&tab=service_plan).
3. Cuando el aprovisionamiento termine, da **Continue**.
4. Tu cuenta global trae un subaccount (tile **trial**) y un space. Cockpit: <https://cockpit.hanatrial.ondemand.com/trial/>

<img src="../img/trial-region.png" alt="Elegir región" width="480">

*Elegir región · Imagen: SAP Developers, Get an Account on SAP BTP Trial (CC BY 4.0)*

<img src="../img/trial-lista.png" alt="Cuenta lista" width="560">

*Cuenta lista · Imagen: SAP Developers, Get an Account on SAP BTP Trial (CC BY 4.0)*

<img src="../img/trial-subaccount.png" alt="Subaccount trial" width="640">

*Subaccount trial · Imagen: SAP Developers, Get an Account on SAP BTP Trial (CC BY 4.0)*

## Paso 3. Crea tu ambiente ABAP Cloud

📖 Tutorial: [Create an SAP BTP ABAP Environment Trial User](https://developers.sap.com/tutorials/abap-environment-trial-onboarding.html) (15 min)

> ⚠️ Revisa primero la [disponibilidad de los trials de SAP](https://community.sap.com/t5/technology-blog-posts-by-sap/sap-trial-environments-current-availability/ba-p/14530369).

### 3.1 Entra a tu cuenta trial

1. Abre <https://cockpit.hanatrial.ondemand.com/> y da **Go To Your Trial Account**.
2. La primera vez eliges región y esperas unos minutos a que se creen global account, subaccount, org y space.
3. Da **Continue**.

<img src="../img/cockpit-inicio.png" alt="Inicio del cockpit trial" width="640">

*Inicio del cockpit trial · Imagen: SAP Developers, Create an SAP BTP ABAP Environment Trial User (CC BY 4.0)*

<img src="../img/cockpit-creacion.png" alt="Creación de la cuenta" width="420">

*Creación de la cuenta · Imagen: SAP Developers, Create an SAP BTP ABAP Environment Trial User (CC BY 4.0)*

### 3.2 Ejecuta el booster y copia la URL

1. En la cuenta global, menú izquierdo, entra a **Boosters**.
2. Tile **Prepare an Account for ABAP Trial** › **Start**. Solo puede existir una instancia a la vez.
3. Espera a **Booster executed successfully**.
4. **Go to instance** › selecciona la instancia › **Copy link**. Esa URL es tu sistema ABAP Cloud: guárdala.

<img src="../img/booster.png" alt="Tile del booster" width="640">

*Tile del booster · Imagen: SAP Developers, Create an SAP BTP ABAP Environment Trial User (CC BY 4.0)*

<img src="../img/booster-progreso.png" alt="Progreso" width="480">

*Progreso · Imagen: SAP Developers, Create an SAP BTP ABAP Environment Trial User (CC BY 4.0)*

<img src="../img/booster-instancia.png" alt="Go to Instance" width="640">

*Go to Instance · Imagen: SAP Developers, Create an SAP BTP ABAP Environment Trial User (CC BY 4.0)*

## Paso 4. Conecta VS Code a tu sistema

### 4.1 Instala ADT en Visual Studio Code

📖 Tutorial: [ABAP Development Tools for Visual Studio Code](https://developers.sap.com/tutorials/abap-environment-adt-vscode.html) (30 min)

1. Abre **Extensiones** con `Ctrl+Shift+X`.
2. Busca **ABAP Development Tools** (publicada por SAP) y da **Install**.
3. Comprueba: `Ctrl+Shift+P` y escribe `ABAP`; deben aparecer los comandos de ABAP.

<img src="../img/adt-extension.png" alt="Extensión instalada" width="480">

*Extensión instalada · Imagen: SAP Developers, ABAP Development Tools for Visual Studio Code (CC BY 4.0)*

<img src="../img/adt-comandos.png" alt="Comandos ABAP en la Command Palette" width="640">

*Comandos ABAP en la Command Palette · Imagen: SAP Developers, ABAP Development Tools for Visual Studio Code (CC BY 4.0)*

| Atajo | Acción |
|---|---|
| `Ctrl+Shift+A` | Abrir objeto |
| `Ctrl+F3` | Activar |
| `Ctrl+Shift+F3` | Activar todo |
| `Ctrl+Shift+F10` | ABAP Unit |

### 4.2 Crea el destino

El ADT MCP Server **solo arranca cuando hay un destino activo en el workspace**.

`Ctrl+Shift+P` › **ABAP: New Destination...**

| Tipo | Cómo crearlo |
|---|---|
| **HTTP** | BTP / S/4HANA Cloud Public: elige **HTTP**, pega la URL del booster `https://<system-id>.abap.<region>.hana.ondemand.com` y da un ID corto |
| **RFC** | S/4HANA on-premise 2025+ / Private Edition: elige **RFC**, el sistema de SAP Logon, usuario, mandante e idioma |

1. Agrega el destino con **Add Destination to Workspace** o con *ABAP: Add Destination as Folder to the Workspace...*
2. Ejecuta *ABAP: Log On to Destination*: en HTTP se abre el navegador para autenticarte; en RFC usa SAP Logon.
3. El sistema aparece como carpeta en el **Explorer**.

<img src="../img/destino-creado.png" alt="Destino creado" width="480">

*Destino creado · Imagen: SAP Developers, ABAP Development Tools for Visual Studio Code (CC BY 4.0)*

<img src="../img/destino-logon.png" alt="Log On: abrir en el navegador" width="560">

*Log On: abrir en el navegador · Imagen: SAP Developers, ABAP Development Tools for Visual Studio Code (CC BY 4.0)*

<img src="../img/destino-explorer.png" alt="Explorer" width="260">

*Explorer · Imagen: SAP Developers, ABAP Development Tools for Visual Studio Code (CC BY 4.0)*

### 4.3 Sistema, mandante, usuario y contraseña

El ADT MCP Server **no tiene configuración propia de credenciales**: usa el destino ABAP de VS Code con el que ya iniciaste sesión.

| Dato | HTTP (BTP ABAP / S/4HANA Cloud Public) | RFC (S/4HANA on-premise 2025+ / Private Edition) |
|---|---|---|
| **Sistema** | URL `https://<system-id>.abap.<region>.hana.ondemand.com` | Se elige de la lista de **SAP Logon** (debe existir la entrada en SAP GUI) |
| **Mandante** | No se captura: lo define la URL | Se captura al crear el destino (p. ej. `100`) |
| **Usuario** | El de tu cuenta (en el trial, el de tu cuenta SAP BTP) | Se captura al crear el destino; además el idioma (p. ej. `ES`) |
| **Contraseña** | Se ingresa en el **navegador** al hacer *ABAP: Log On to Destination* | Se usa tu acceso de **SAP Logon** al hacer *ABAP: Log On to Destination* |

1. Para revisar o corregir un destino: `Ctrl+Shift+P` › *ABAP: Open Destination Settings (JSON)*.
2. Antes de usar el agente, confirma que el destino está **en el workspace** y con **sesión iniciada**. Si la sesión expira, vuelve a ejecutar *ABAP: Log On to Destination*.
3. No escribas contraseñas en el chat ni en los archivos de instrucciones.

<img src="../img/destino-settings.png" alt="Configuración del destino" width="560">

*Configuración del destino · Imagen: SAP Developers, ABAP Development Tools for Visual Studio Code (CC BY 4.0)*

<img src="../img/destino-logon-comando.png" alt="Log On to Destination" width="560">

*Log On to Destination · Imagen: SAP Developers, ABAP Development Tools for Visual Studio Code (CC BY 4.0)*

<details>
<summary><b>4.4 Varios clientes y conexiones mixtas (RFC y ABAP Cloud)</b></summary>

- **Un destino por sistema y mandante.** Puedes tener destinos HTTP (ABAP Cloud) y RFC (on-premise) al mismo tiempo.
- **Nombres claros en el ID del destino**, por ejemplo `CLIENTEA_DEV_100` o `BTP_TRIAL`.
- **Un workspace por cliente** (*File › Save Workspace As...*) con solo sus destinos, para no mezclar sistemas. Ábrelo con *File › Open Workspace from File...*
- **Di el destino en tu prompt** cuando haya más de uno: *"en el destino CLIENTEA_DEV_100 crea..."*. La herramienta `abap_destination_list` los lista.
- **Reglas por cliente:** un `AGENTS.md` en la carpeta del proyecto. Codex lo combina con el global y el más cercano a la carpeta de trabajo tiene prioridad.
- **Revisa siempre** en la confirmación en qué destino va a crear, activar o transportar.

| Workspace | Destinos | Reglas |
|---|---|---|
| Cliente A | `CLIENTEA_DEV_100` (RFC), `CLIENTEA_QAS_200` (RFC) | `AGENTS.md` del proyecto A |
| Cliente B | `CLIENTEB_BTP_DEV` (HTTP) | `AGENTS.md` del proyecto B |
| Laboratorio | `BTP_TRIAL` (HTTP) | Solo `AGENTS.md` global |

</details>

## Paso 5. Prepara Codex

📖 Documentación: [Codex: IDE extension](https://learn.chatgpt.com/docs/codex/ide)

1. Extensiones (`Ctrl+Shift+X`) › busca **Codex** (OpenAI, `openai.chatgpt`) › **Install**.
2. Abre Codex con su ícono; si no aparece: `Ctrl+Shift+P` › *Codex: Open Codex Sidebar*.
3. Inicia sesión con tu cuenta de ChatGPT cuando lo pida.
4. La configuración de Codex vive en `%USERPROFILE%\.codex` (`config.toml` y `AGENTS.md`) y la comparten la extensión, el CLI y la app de escritorio.

<img src="../img/codex-panel.png" alt="Panel de Codex en VS Code (destino oculto)" width="320">

*Panel de Codex en VS Code (destino oculto)*

## Paso 6. Conecta el MCP de SAP

### 6.1 Activa el ADT MCP Server

📖 Tutorial: [Enable the ADT MCP Server in ABAP Development Tools for VS Code](https://developers.sap.com/tutorials/abap-dev-adt-mcp-server-tools.html) (15 min)

1. `Ctrl+Shift+P` › **Preferences: Open Settings (UI)**.
2. Busca `adt mcp` y marca **Adt: Enable MCP Server**.
3. Opcional: el puerto por defecto es **2236**; cámbialo solo si está ocupado.
4. Recarga VS Code si lo pide y confirma que el destino sigue en el workspace.

Equivalente en `settings.json`:

```json
"adt.mcpServer.enabled": true
```

<img src="../img/mcp-activado.png" alt="Setting activado" width="640">

*Setting activado · Imagen: SAP Developers, Enable the ADT MCP Server in ABAP Development Tools for VS Code (CC BY 4.0)*

<img src="../img/mcp-detalle.png" alt="Detalle del setting" width="640">

*Detalle del setting · Imagen: SAP Developers, Enable the ADT MCP Server in ABAP Development Tools for VS Code (CC BY 4.0)*

### 6.2 Verifica que el servidor está corriendo

1. Aviso en la barra de estado: *ADT MCP Server running on port 2236*.

<img src="../img/mcp-notificacion.png" alt="Notificación" width="480">

*Notificación · Imagen: SAP Developers, Enable the ADT MCP Server in ABAP Development Tools for VS Code (CC BY 4.0)*

2. `Ctrl+Shift+P` › **MCP: List Servers** › **ADT MCP Server**. Si dice *Stopped*, elige **Start Server**.

<img src="../img/mcp-lista.png" alt="MCP: List Servers" width="560">

*MCP: List Servers · Imagen: SAP Developers, Enable the ADT MCP Server in ABAP Development Tools for VS Code (CC BY 4.0)*

3. Vista **Output** › canal *MCP: ADT MCP Servers*: debe decir *Running* y *Discovered ... tools*.

<img src="../img/mcp-output.png" alt="Output del servidor" width="640">

*Output del servidor · Imagen: SAP Developers, Enable the ADT MCP Server in ABAP Development Tools for VS Code (CC BY 4.0)*

> Para los ejercicios, marca también **Enable Edit File tool** en los settings de `adt mcp`: Codex la necesita para editar código ABAP.

### 6.3 El puente entre Codex y el MCP de SAP

📖 Documentación: [Codex: Model Context Protocol (MCP)](https://learn.chatgpt.com/docs/extend/mcp)

El ADT MCP Server pide un **token Bearer** que SAP **regenera cada vez que arranca VS Code**. Este puente (Python, solo biblioteca estándar) recibe a Codex por stdio, lee el token vigente en cada llamada y reabre la sesión si VS Code se reinició.

**Descarga [scripts/adt-mcp-bridge.py](../scripts/adt-mcp-bridge.py)** y guárdalo como `%USERPROFILE%\.codex\adt-mcp-bridge.py`.

<details>
<summary>Ver el código del puente</summary>

```python
import json, os, re, sys, threading, urllib.request, urllib.error
# Puente stdio <-> HTTP: Codex <-> ADT MCP Server de SAP (lee el token vigente de VS Code en cada llamada)
S = os.path.join(os.environ["APPDATA"], "Code", "User", "settings.json")
st, lock = {"sid": None, "init": None}, threading.Lock()
def cfg():
    t = open(S, encoding="utf-8").read()
    t = re.sub(r"^\s*//.*$", "", t, flags=re.M); t = re.sub(r",(\s*[}\]])", r"\1", t)
    c = json.loads(t)
    return f"http://localhost:{c.get('adt.mcpServer.port', 2236)}/mcp", c.get("adt.mcpServer.token", "")
def post(msg, sid=True):
    url, tok = cfg()
    h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
         "Authorization": "Bearer " + tok}
    if sid and st["sid"]: h["Mcp-Session-Id"] = st["sid"]
    with urllib.request.urlopen(urllib.request.Request(url, json.dumps(msg).encode(), h), timeout=300) as r:
        st["sid"] = r.headers.get("Mcp-Session-Id") or st["sid"]
        body, ct = r.read().decode("utf-8"), r.headers.get("Content-Type", "")
    if not body.strip(): return []
    if "event-stream" in ct:
        return [json.loads(l[5:]) for l in body.splitlines() if l.startswith("data:") and l[5:].strip()]
    d = json.loads(body); return d if isinstance(d, list) else [d]
def out(m):
    with lock: sys.stdout.write(json.dumps(m, ensure_ascii=False) + "\n"); sys.stdout.flush()
def handle(m):
    try:
        try: rs = post(m)
        except urllib.error.HTTPError as e:   # sesión vencida: se reabre
            if e.code not in (400, 404) or not st["init"]: raise
            st["sid"] = None; post(dict(st["init"], id="reinit"), False)
            post({"jsonrpc": "2.0", "method": "notifications/initialized"}); rs = post(m)
        for r in rs: out(r)
    except Exception as e:
        if "id" in m: out({"jsonrpc": "2.0", "id": m["id"], "error": {
                       "code": -32000, "message": f"ADT MCP Server no disponible: {e}"}})
sys.stdin.reconfigure(encoding="utf-8"); sys.stdout.reconfigure(encoding="utf-8", newline="\n")
for line in sys.stdin:
    if not line.strip(): continue
    m = json.loads(line)
    if m.get("method") == "initialize": st["init"] = m; handle(m)
    else: threading.Thread(target=handle, args=(m,), daemon=True).start()
```

</details>

### 6.4 Registra el servidor en config.toml

Agrega al final de `%USERPROFILE%\.codex\config.toml` (respáldalo antes), cambiando `<tu_usuario>`:

```toml
[mcp_servers.adt-mcp-server]
command = "python"
args = ['C:\Users\<tu_usuario>\.codex\adt-mcp-bridge.py']
startup_timeout_sec = 30
tool_timeout_sec = 300
```

1. Guarda y abre una conversación nueva en Codex (o *Developer: Reload Window*).
2. Comprueba en Codex: engrane › **Codex settings › MCP servers**: `adt-mcp-server` debe aparecer activado.
3. VS Code debe estar abierto con un destino ABAP en el workspace y la sesión iniciada.

<img src="../img/codex-mcp.png" alt="Codex settings › MCP servers" width="480">

*Codex settings › MCP servers*

### 6.5 Verifica la conexión y las herramientas

1. Con el CLI de Codex ejecuta `codex mcp list`: el servidor debe estar **enabled**.

<img src="../img/codex-mcp-list.png" alt="Salida de codex mcp list" width="640">

*Salida de codex mcp list*

2. En el chat de Codex: *lista los destinos con adt-mcp-server*. Codex pedirá **aprobación** para usar la herramienta: apruébala y debe responder con tus destinos.

<img src="../img/codex-prueba.png" alt="Prueba en Codex (destino oculto)" width="420">

*Prueba en Codex (destino oculto)*

| Herramienta (ADT MCP Server 3.62) | Qué hace |
|---|---|
| `abap_destination_list` | Lista los destinos |
| `abap_repository_search_object` | Busca objetos por nombre |
| `abap_object_read_file` / `abap_object_edit_file` | Lee / edita el código fuente |
| `abap_object_validate_creation` / `abap_object_create` | Valida y crea objetos |
| `abap_object_check` / `abap_object_activate` | Sintaxis y activación |
| `abap_objects_generator_list` / `_run` | Generadores RAP |
| `abap_unit_run_tests` | ABAP Unit |
| `abap_atc_run_start` / `abap_atc_run_get_result` | ATC |
| `abap_transport_create_request` / `_get_request` | Órdenes de transporte |

*Los nombres cambian entre versiones: el tutorial de SAP muestra nombres anteriores.*

## Paso 7. Dale tus reglas

### 7.1 Crea AGENTS.md

📖 Documentación: [Codex: Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

1. Crea `%USERPROFILE%\.codex\AGENTS.md`: son instrucciones **globales** que Codex aplica en todas tus conversaciones.
2. Escribe las reglas en Markdown (sección 7.2): conexión, paquetes, herramientas del MCP, nomenclatura, código y pruebas.
3. Reglas por proyecto o cliente: un `AGENTS.md` en la carpeta del proyecto. Codex los concatena desde la raíz y el más cercano a la carpeta de trabajo tiene prioridad.
4. Si existe `AGENTS.override.md` en la carpeta de Codex, se usa en lugar de `AGENTS.md`.
5. Los cambios aplican en la siguiente conversación.

<img src="../img/codex-agents.png" alt="AGENTS.md abierto en VS Code" width="480">

*AGENTS.md abierto en VS Code*

### 7.2 Ejemplo de AGENTS.md

Adaptado de la plantilla de instrucciones de SAP. Reemplaza los valores entre `< >` con los de tu proyecto.

```markdown
# ABAP developer rules (SAP)
When a task involves ABAP objects in a SAP system (create, read, change, activate, test, ATC, code review or naming),
act as an expert ABAP developer (ABAP Cloud, ABAP Objects, RAP, CDS) and follow these rules.
## Connection (MCP)
- "adt-mcp-server" is the SAP ADT MCP Server from ABAP Development Tools for VS Code. It only works while VS Code is
  open with an ABAP destination in the workspace and logged on. If it fails, tell the user to open VS Code, check the
  destination and run "ABAP: Log On to Destination". Never ask for or handle SAP passwords.
- Use abap_destination_list to see the systems; if there is more than one, ask which one to use.
## General
- Always use cloud compliant ABAP syntax and released APIs (ABAP Cloud).
- The package $TMP / <your_local_package> is used for local development. No transport is needed there.
- For transportable objects use package <your_package> and ask the user for the transport request.
- Find with abap_repository_search_object; read/edit with abap_object_read_file / abap_object_edit_file;
  create with abap_object_validate_creation + abap_object_create; check with abap_object_check;
  activate with abap_object_activate; unit tests with abap_unit_run_tests; ATC with abap_atc_run_start.
- Always activate the ABAP object after editing.
## Naming conventions
- Classes: ZCL_<module>_<name>   Interfaces: ZIF_<module>_<name>   Exceptions: ZCX_<module>_<name>
- Local variables lv_ / ls_ / lt_ / lo_, importing iv_ / is_ / it_ / io_, returning rv_ / rs_ / rt_
- Constants gc_, attributes mv_ / mt_ / mo_
- Message class <your_message_class> for all user messages (no hard-coded texts).
## Coding rules
- No COMMIT WORK inside reusable classes; the caller decides.
- Class-based exceptions only (ZCX_...); never MESSAGE ... TYPE 'E' in classes.
- Use modern syntax (inline declarations, VALUE, COND, string templates).
## Testing instructions
- ALWAYS run unit tests after adding new tests or changing source code.
- You MUST add unit tests to the test class include, which is a dedicated file.
```

## Si algo no funciona

1. VS Code abierto, **destino en el workspace** y sesión iniciada (*ABAP: Log On to Destination*). Tras reiniciar VS Code, vuelve a iniciar sesión.
2. **Adt: Enable MCP Server** activo; el puente toma el puerto y el token de la configuración de VS Code.
3. Si la lista de destinos sale vacía, el destino no tiene sesión iniciada.
4. Revisa `config.toml`: rutas entre comillas simples y Python en el PATH.
5. Abre una conversación nueva tras cambiar la configuración o el `AGENTS.md`.

## Úsalo con seguridad

- SAP marca el ADT MCP Server como **experimental**: no es para uso productivo; trabaja en **desarrollo o trial**.
- Revisa cada **aprobación** que pide Codex antes de crear, editar o activar objetos.
- Nunca escribas contraseñas SAP en el chat ni en `AGENTS.md`.
- Si solo tienes autorización local, déjalo explícito en `AGENTS.md` (paquete `$TMP`, sin órdenes de transporte).
- Las reglas de Codex son **independientes** de las de Copilot y Claude: si cambias una, actualiza las demás.
- Consulta [Security Considerations and Recommendations](https://help.sap.com/docs/abap-cloud/abap-development-tools-for-visual-studio-code/security-recommendations-and-considerations) de SAP.

## Siguiente paso: ¡tu ejercicio! 🎉

- 🟢 **S/4HANA (RFC):** [Explica código y crea un ALV](../ejercicios/s4hana-explica-y-alv.md)
- 🔵 **ABAP Cloud (HTTP):** [Explica código y crea una app RAP](../ejercicios/abap-cloud-explica-y-rap.md)

## Referencias

| Fuente | Recurso |
|---|---|
| SAP Developers | [Get an Account on SAP BTP Trial](https://developers.sap.com/tutorials/hcp-create-trial-account.html) |
| SAP Developers | [Create an SAP BTP ABAP Environment Trial User](https://developers.sap.com/tutorials/abap-environment-trial-onboarding.html) |
| SAP Developers | [ABAP Development Tools for Visual Studio Code](https://developers.sap.com/tutorials/abap-environment-adt-vscode.html) |
| SAP Developers | [Enable the ADT MCP Server in ABAP Development Tools for VS Code](https://developers.sap.com/tutorials/abap-dev-adt-mcp-server-tools.html) |
| SAP Help | [ADT MCP Tools](https://help.sap.com/docs/abap-cloud/abap-development-tools-for-visual-studio-code/mcp-tools?locale=en-US) |
| SAP Help | [Security Considerations and Recommendations](https://help.sap.com/docs/abap-cloud/abap-development-tools-for-visual-studio-code/security-recommendations-and-considerations) |
| OpenAI | [Codex: IDE extension](https://learn.chatgpt.com/docs/codex/ide) |
| OpenAI | [Codex: Model Context Protocol (MCP)](https://learn.chatgpt.com/docs/extend/mcp) |
| OpenAI | [Codex: Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| VS Marketplace | [Codex (openai.chatgpt)](https://marketplace.visualstudio.com/items?itemName=openai.chatgpt) |
| Especificación | [Model Context Protocol](https://modelcontextprotocol.io/) |

---

**Créditos de imágenes:** las capturas que indican "SAP Developers" provienen de los tutoriales citados (repositorios [sap-tutorials/Tutorials](https://github.com/sap-tutorials/Tutorials) y [sap-tutorials/abap-core-development](https://github.com/sap-tutorials/abap-core-development)), © SAP SE, licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); se reproducen sin cambios salvo el escalado. Las capturas de Codex son propias.

[⬅️ Volver al inicio](../README.md)

## Anexo. MCP de la comunidad y archivo .env

> Opcional, **no se usa en los ejercicios**. Es para sistemas **sin ADT MCP Server** (ECC o S/4HANA anterior a 2025) o para conectar sin un destino de VS Code.

<details>
<summary><b>A.1 Qué son e instalación</b></summary>

- [mcp-abap-adt](https://github.com/mario-andreschak/mcp-abap-adt): 16 herramientas de **solo lectura** (programas, clases, tablas, CDS, paquetes).
- [mcp-abap-abap-adt-api](https://github.com/mario-andreschak/mcp-abap-abap-adt-api): 128 herramientas (leer, editar, activar, ATC, ABAP Unit, transportes, abapGit).
- Los dos usan la **API REST de ADT** (`/sap/bc/adt`) y toman sistema, usuario y contraseña de un **archivo .env**. Un solo archivo sirve para los dos.
- **No son de SAP:** son proyectos open source de la comunidad, sin soporte oficial. Úsalos solo en desarrollo.
- **Requisitos:** Node.js 20 o superior y Git. En SAP: servicio `/sap/bc/adt` activo en **SICF** y un usuario con autorizaciones de desarrollo y de ADT (`S_ADT_RES`, `S_DEVELOP`).

```mermaid
flowchart LR
    A["Asistente<br/>Copilot / Claude / Codex"] --> B["Servidor MCP (Node.js)<br/>lee sap-mcp.env"] --> C["HTTPS /sap/bc/adt<br/>ICM o Web Dispatcher"] --> D["Sistema SAP<br/>S/4HANA, ECC o ABAP Cloud"]
```

Instalación (PowerShell, una sola vez):

```powershell
mkdir C:\Tools; cd C:\Tools
git clone https://github.com/mario-andreschak/mcp-abap-adt.git
cd mcp-abap-adt
npm install
npm run build
cd C:\Tools
git clone https://github.com/mario-andreschak/mcp-abap-abap-adt-api.git
cd mcp-abap-abap-adt-api
npm install
npm run build
```

Cada uno deja su servidor en `dist\index.js`. Para actualizarlos: `git pull` y otra vez `npm install` y `npm run build`.

</details>

<details>
<summary><b>A.2 El archivo .env para SAP on-premise (S/4HANA o ECC)</b></summary>

> **Importante:** estos servidores **no usan RFC ni SAP Logon**. Siempre se conectan por **HTTPS** al ICM del sistema. Aunque en VS Code tu destino sea RFC, en el .env va la **URL HTTPS** del mismo servidor.

Crea `C:\Tools\sap-mcp.env` con el Bloc de notas o VS Code:

```ini
# Sistema on-premise: protocolo, host y puerto HTTPS
SAP_URL=https://<host>:<puerto_https>
SAP_CLIENT=100
SAP_LANGUAGE=ES
# El mismo usuario en las dos variables:
# SAP_USERNAME lo lee mcp-abap-adt
# SAP_USER lo lee mcp-abap-abap-adt-api
SAP_USERNAME=<usuario>
SAP_USER=<usuario>
SAP_PASSWORD="<contraseña>"
```

1. **Host:** en SAP Logon, clic derecho en el sistema › *Propiedades › Servidor de aplicación*. Si la entrada usa grupo de logon o servidor de mensajes, pide a Basis la URL del Web Dispatcher.
2. **Puerto:** transacción **SMICM** › *Pasar a › Servicios*, puerto del protocolo **HTTPS**. Suele ser 443 + número de instancia (instancia 00 → **44300**).
3. **Prueba la URL** en el navegador: `https://<host>:<puerto>/sap/bc/adt/discovery?sap-client=100`. Debe pedir usuario y responder XML; si no, pide a Basis activar `/sap/bc/adt` en SICF.

| Variable | Regla |
|---|---|
| `SAP_URL` | Solo `https://host:puerto`, sin `/sap/bc/adt` ni otra ruta |
| `SAP_CLIENT` / `SAP_LANGUAGE` | Mandante de 3 dígitos / idioma de 2 letras |
| `SAP_PASSWORD` | Entre comillas dobles si tiene `#`, espacios o comillas |

</details>

<details>
<summary><b>A.3 ABAP Cloud y seguridad del archivo .env</b></summary>

**ABAP Cloud (SAP BTP ABAP environment, S/4HANA Cloud)**

```ini
# ABAP Cloud: URL del service key, sin mandante
SAP_URL=https://<id>.abap.<region>.hana.ondemand.com
SAP_USER=<tu_usuario_o_correo>
SAP_BEARER_TOKEN=<token_OAuth_vigente>
```

- **URL:** BTP cockpit › subcuenta › *Instances and Subscriptions* › instancia ABAP › *Service Keys › View*: campo `url`. El mandante no se captura.
- **Contraseña:** los usuarios de BTP entran por **SSO en el navegador**, así que usuario y contraseña **no funcionan**.
- Solo **mcp-abap-abap-adt-api** acepta `SAP_BEARER_TOKEN`: un token OAuth que te da un proceso autorizado por tu administrador. **Caduca**, y al renovarlo hay que reiniciar el servidor. **mcp-abap-adt** no conecta a ABAP Cloud.
- **Recomendado:** para ABAP Cloud usa el **ADT MCP Server oficial** de los pasos anteriores: no guarda contraseñas.

**Protege el archivo .env**

- Guárdalo **fuera** de OneDrive, de repositorios Git y de carpetas compartidas (por ejemplo, en `C:\Tools`).
- Deja el acceso **solo a tu usuario** (PowerShell):

```powershell
icacls C:\Tools\sap-mcp.env /inheritance:r /grant:r "${env:USERNAME}:(R,W)"
```

- **Nunca** escribas la contraseña en el chat ni en los archivos de reglas o instrucciones.
- Usa un usuario de **desarrollo** con permisos mínimos y cambia su contraseña si el archivo se expone.
- **Certificado interno** (autofirmado): `SAP_CA_FILE=C:\Tools\certs\ca.pem` para mcp-abap-adt, y para mcp-abap-abap-adt-api `setx NODE_EXTRA_CA_CERTS C:\Tools\certs\ca.pem` (no permite desactivar TLS).
- **Varios sistemas:** un .env por sistema y mandante (`sap-clientea-dev100.env`) y una entrada de servidor por archivo, con nombre distinto (`mcp-abap-adt-clientea`).
- Si cambias el .env, **reinicia el servidor** para que lo tome.

</details>

<details>
<summary><b>A.4 Conecta los servidores</b></summary>

Agrega al final de `%USERPROFILE%\.codex\config.toml` (respáldalo antes). La opción `--env-file` de Node carga el .env:

```toml
[mcp_servers.mcp-abap-adt]
command = "node"
args = ['--env-file=C:\Tools\sap-mcp.env',
        'C:\Tools\mcp-abap-adt\dist\index.js']
startup_timeout_sec = 30
[mcp_servers.mcp-abap-abap-adt-api]
command = "node"
args = ['--env-file=C:\Tools\sap-mcp.env',
        'C:\Tools\mcp-abap-abap-adt-api\dist\index.js']
startup_timeout_sec = 30
```

1. Usa comillas simples en las rutas de TOML para que `\` no se interprete como escape.
2. Verifica con `codex mcp list`: los dos deben aparecer como **enabled**.
3. Abre una conversación nueva en Codex (o *Developer: Reload Window*).
4. Prueba: *"Con mcp-abap-adt busca el programa &lt;Z_PROGRAMA&gt; y explícalo"*. Aprueba cada llamada.
5. Para que tus reglas los cubran, menciónalos en `AGENTS.md`.

**Errores comunes**

| Mensaje | Qué revisar |
|---|---|
| *Missing required environment variables* | Falta una variable o la ruta del .env es incorrecta |
| *SAP_URL must contain only an HTTP(S) origin* | Quita la ruta de la URL |
| **401** | Usuario, contraseña o mandante |
| Error de certificado | Sección A.3 |

</details>
