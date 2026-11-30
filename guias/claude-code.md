# Conecta Claude Code con SAP

Guía paso a paso · SAP Inside Track México · León 2026

[⬅️ Volver al inicio](../README.md)

| Paso | Qué haces |
|---|---|
| [1. Prerrequisitos](#paso-1-prerrequisitos) | VS Code, Claude Code y un sistema ABAP compatible |
| [2. Cuenta SAP BTP Trial](#paso-2-crea-tu-cuenta-sap-btp-trial) | Registro en sap.com y alta del trial |
| [3. Ambiente ABAP Cloud](#paso-3-crea-tu-ambiente-abap-cloud) | Booster *Prepare an Account for ABAP Trial* |
| [4. ADT en VS Code](#paso-4-conecta-vs-code-a-tu-sistema) | Extensión de SAP y conexión al sistema |
| [5. Claude Code](#paso-5-prepara-claude-code) | Instalación e inicio de sesión |
| [6. MCP de SAP](#paso-6-conecta-el-mcp-de-sap) | Activar el ADT MCP Server y conectarlo |
| [7. Reglas](#paso-7-dale-tus-reglas) | Agente `abap-developer` y `CLAUDE.md` |

> 💡 SAP marca el ADT MCP Server como **experimental**: úsalo en desarrollo o trial. Las reglas de cada IA son independientes.

## Paso 1. Prerrequisitos

- [Visual Studio Code](https://code.visualstudio.com/) 1.94 o superior.
- Cuenta de Claude con Claude Code: plan **Pro, Max, Team o Enterprise**, o cuenta de **Claude Console** (el plan gratuito no incluye Claude Code).
- Extensión **Claude Code** de Anthropic (`anthropic.claude-code`) y el CLI `claude` para registrar el MCP.
- **Python 3** en el PATH: lo usa un pequeño script que entrega a Claude el token del MCP de SAP.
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
- **Reglas por cliente:** un agente por cliente (`abap-cliente-a.md`) con su nomenclatura, o la carpeta `.claude/agents` dentro del proyecto de ese cliente.
- **Revisa siempre** en la confirmación en qué destino va a crear, activar o transportar.

| Workspace | Destinos | Reglas |
|---|---|---|
| Cliente A | `CLIENTEA_DEV_100` (RFC), `CLIENTEA_QAS_200` (RFC) | Agente `abap-cliente-a` |
| Cliente B | `CLIENTEB_BTP_DEV` (HTTP) | Agente `abap-cliente-b` |
| Laboratorio | `BTP_TRIAL` (HTTP) | Agente `abap-developer` |

</details>

## Paso 5. Prepara Claude Code

📖 Documentación: [Claude Code: Visual Studio Code](https://code.claude.com/docs/en/vs-code)

1. Extensiones (`Ctrl+Shift+X`) › busca **Claude Code** (Anthropic, `anthropic.claude-code`) › **Install**.
2. Abre el panel con **✻ Claude Code** en la barra de estado (abajo a la derecha) o con el ícono de Claude en la barra del editor.
3. La primera vez da **Sign in** y autoriza en el navegador con tu cuenta de Claude.
4. Instala también el CLI (PowerShell); lo usarás para registrar el MCP:

```powershell
irm https://claude.ai/install.ps1 | iex
claude --version
```

La extensión y el CLI comparten tu configuración de usuario (`%USERPROFILE%\.claude` y `.claude.json`): lo que configures en uno aplica en el otro. 📖 Documentación: [Claude Code: Set up](https://code.claude.com/docs/en/setup)

<img src="../img/claude-panel.png" alt="Panel de Claude Code" width="320">

*Panel de Claude Code*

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

> Para los ejercicios, marca también **Enable Edit File tool** en los settings de `adt mcp`: Claude Code la necesita para editar código ABAP.

### 6.3 Conecta Claude al ADT MCP Server

📖 Documentación: [Claude Code: Connect to tools via MCP](https://code.claude.com/docs/en/mcp)

El ADT MCP Server escucha en `http://localhost:2236/mcp` y pide un **token Bearer** que la extensión de SAP **regenera cada vez que arranca** y guarda en VS Code (`adt.mcpServer.token`). Para no copiarlo a mano, un script lo lee al conectar (`headersHelper`).

**1.** Guarda este script como `%USERPROFILE%\.claude\adt-mcp-headers.py` (también está en [scripts/adt-mcp-headers.py](../scripts/adt-mcp-headers.py)):

```python
import json, os, re
settings = os.path.join(os.environ["APPDATA"], "Code", "User", "settings.json")
text = open(settings, encoding="utf-8").read()
text = re.sub(r"^\s*//.*$", "", text, flags=re.M)      # quita comentarios
text = re.sub(r",(\s*[}\]])", r"\1", text)             # quita comas finales
token = json.loads(text).get("adt.mcpServer.token", "")
print(json.dumps({"Authorization": f"Bearer {token}"}))
```

**2.** Regístralo para tu usuario (todos tus proyectos). En **Git Bash** o **PowerShell 7**, cambiando `<tu_usuario>`:

```bash
claude mcp add-json --scope user adt-mcp-server '{
  "type": "http",
  "url": "http://localhost:2236/mcp",
  "headersHelper": "python C:/Users/<tu_usuario>/.claude/adt-mcp-headers.py"
}'
```

En **Windows PowerShell 5.1** escapa las comillas internas: `'{\"type\":\"http\", ...}'`. VS Code debe estar abierto con un destino ABAP y la sesión iniciada.

### 6.4 Verifica la conexión y las herramientas

1. En la terminal ejecuta `claude mcp list`. Debe decir **✔ Connected**.

<img src="../img/claude-mcp-list.png" alt="Salida de claude mcp list" width="640">

*Salida de claude mcp list*

2. En el panel de Claude Code: botón **/** › **MCP servers**, o escribe `/mcp`. Abre una conversación nueva para que tome la configuración.

<img src="../img/claude-menu.png" alt="Menú de comandos del panel" width="320">

*Menú de comandos del panel*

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

*En Claude se llaman `mcp__adt-mcp-server__<herramienta>`. Los nombres cambian entre versiones: el tutorial de SAP muestra nombres anteriores.*

## Paso 7. Dale tus reglas

### 7.1 Crea el agente ABAP

📖 Documentación: [Claude Code: Subagents](https://code.claude.com/docs/en/sub-agents)

1. Crea la carpeta `%USERPROFILE%\.claude\agents` (agentes de usuario: aplican en todos tus proyectos).
2. Crea el archivo `abap-developer.md`: un encabezado YAML con `name` y `description` (le dice a Claude cuándo usarlo) y abajo las reglas en Markdown.
3. Pega las reglas de la sección 7.2 y guarda. VS Code lo reconoce como **Agent** en la barra de estado.
4. Para reglas por cliente, crea agentes con otro nombre (`abap-cliente-a.md`) o ponlos en la carpeta `.claude/agents` del proyecto de ese cliente (tienen prioridad sobre los de usuario).
5. Los cambios aplican en la siguiente conversación.

<img src="../img/claude-agente.png" alt="Archivo del agente abierto en VS Code" width="480">

*Archivo del agente abierto en VS Code*

### 7.2 Ejemplo: abap-developer.md

Adaptado de la plantilla de instrucciones de SAP. Reemplaza los valores entre `< >` con los de tu proyecto.

```markdown
---
name: abap-developer
description: ABAP developer agent for SAP systems connected through the ADT MCP Server (adt-mcp-server).
  Use it for any task that creates, reads, changes, activates, tests or checks ABAP objects.
---
You are an expert ABAP developer (ABAP Cloud, ABAP Objects, RAP, CDS) working through the "adt-mcp-server" MCP server.
## Connection
- If the ADT MCP tools fail, ask the user to open VS Code, check the ABAP destination and run "ABAP: Log On to Destination".
  Never ask for or handle SAP passwords.
- Use abap_destination_list to see the systems; if there is more than one, ask which one to use.
## General
- Always use cloud compliant ABAP syntax and released APIs (ABAP Cloud).
- The package $TMP / <your_local_package> is used for local development. No transport is needed there.
- For transportable objects use package <your_package> and ask the user for the transport request.
- Find with abap_repository_search_object; read/edit with abap_object_read_file / abap_object_edit_file; create with
  abap_object_validate_creation + abap_object_create; check with abap_object_check; activate with abap_object_activate.
- Always activate the ABAP object after editing.
## Naming conventions
- Classes: ZCL_<module>_<name>   Interfaces: ZIF_<module>_<name>   Exceptions: ZCX_<module>_<name>
- Local variables lv_ / ls_ / lt_ / lo_, importing iv_ / is_ / it_ / io_, returning rv_ / rs_ / rt_
- Constants gc_, attributes mv_ / mt_ / mo_. Message class <your_message_class> (no hard-coded texts).
## Coding rules
- No COMMIT WORK inside reusable classes; class-based exceptions only (ZCX_...); modern syntax.
## Testing instructions
- ALWAYS run unit tests (abap_unit_run_tests) after changing source code; tests go in the test class include.
```

### 7.3 Reglas globales y prueba del agente

📖 Documentación: [Claude Code: Memory (CLAUDE.md)](https://code.claude.com/docs/en/memory)

1. Crea `%USERPROFILE%\.claude\CLAUDE.md` para que Claude use el agente en cualquier tarea ABAP:

```markdown
# ABAP / SAP
- For any task on ABAP objects in a SAP system use the
  `abap-developer` agent; it has the rules and naming conventions.
- SAP ADT MCP Server tools are available as `adt-mcp-server`
  (needs VS Code open with an ABAP destination logged on).
```

2. Abre una conversación nueva en el panel de Claude Code y escribe: *usa abap-developer y lista los destinos*.
3. Claude delega al agente; este llama `abap_destination_list` y responde con tus destinos sin modificar nada.
4. Para trabajar en SAP usa el modo **Manual** (`Shift+Tab` en el panel): Claude pedirá permiso antes de crear, editar o activar.

<img src="../img/claude-prueba.png" alt="Prueba del agente en VS Code (destino oculto)" width="560">

*Prueba del agente en VS Code (destino oculto)*

## Si algo no funciona

1. VS Code abierto, **destino en el workspace** y sesión iniciada (*ABAP: Log On to Destination*).
2. **Adt: Enable MCP Server** activo y puerto 2236 libre; si cambias el puerto, cámbialo también en la URL de Claude.
3. Prueba el script: `python %USERPROFILE%\.claude\adt-mcp-headers.py` (en PowerShell, `$env:USERPROFILE` en lugar de `%USERPROFILE%`) debe imprimir el encabezado. ⚠️ **Muestra tu token: no lo compartas ni le tomes captura.**
4. `claude mcp list` o `/mcp` para ver el estado; abre una conversación nueva tras cambiar la configuración.
5. Si Claude pregunta si confías en una carpeta: la configuración de **usuario** (MCP, agente, CLAUDE.md) funciona aunque elijas *Don't trust*.

## Úsalo con seguridad

- SAP marca el ADT MCP Server como **experimental**: no es para uso productivo; trabaja en **desarrollo o trial**.
- Usa el modo **Manual** para que Claude pida permiso antes de crear, editar o activar objetos.
- Nunca escribas contraseñas SAP en el chat, en el agente ni en CLAUDE.md.
- Si solo tienes autorización local, déjalo explícito en el agente (paquete `$TMP`, sin órdenes de transporte).
- Las reglas de Claude (agente y CLAUDE.md) son **independientes** de las de Copilot: si cambias una, actualiza la otra.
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
| Claude Code | [Visual Studio Code](https://code.claude.com/docs/en/vs-code) |
| Claude Code | [Set up (instalación)](https://code.claude.com/docs/en/setup) |
| Claude Code | [Connect to tools via MCP](https://code.claude.com/docs/en/mcp) |
| Claude Code | [Subagents](https://code.claude.com/docs/en/sub-agents) |
| Claude Code | [Memory (CLAUDE.md)](https://code.claude.com/docs/en/memory) |
| Especificación | [Model Context Protocol](https://modelcontextprotocol.io/) |

---

**Créditos de imágenes:** las capturas que indican "SAP Developers" provienen de los tutoriales citados (repositorios [sap-tutorials/Tutorials](https://github.com/sap-tutorials/Tutorials) y [sap-tutorials/abap-core-development](https://github.com/sap-tutorials/abap-core-development)), © SAP SE, licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); se reproducen sin cambios salvo el escalado. Las capturas de Claude Code son propias.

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

Regístralos para tu usuario con el CLI de Claude Code (PowerShell o Git Bash). La opción `--env-file` de Node carga el .env:

```powershell
claude mcp add --scope user mcp-abap-adt -- node --env-file=C:/Tools/sap-mcp.env C:/Tools/mcp-abap-adt/dist/index.js
claude mcp add --scope user mcp-abap-abap-adt-api -- node --env-file=C:/Tools/sap-mcp.env C:/Tools/mcp-abap-abap-adt-api/dist/index.js
```

1. Verifica con `claude mcp list`: los dos deben decir **✔ Connected**.
2. Abre una conversación nueva en Claude Code y revisa `/mcp`.
3. Prueba: *"Con mcp-abap-adt busca el programa &lt;Z_PROGRAMA&gt; y explícalo"*.
4. En Claude, las herramientas se llaman `mcp__mcp-abap-adt__<herramienta>`. Para que el agente `abap-developer` las use, menciónalas en sus reglas.
5. Para quitarlos: `claude mcp remove --scope user mcp-abap-adt`.

**Errores comunes**

| Mensaje | Qué revisar |
|---|---|
| *Missing required environment variables* | Falta una variable o la ruta del .env es incorrecta |
| *SAP_URL must contain only an HTTP(S) origin* | Quita la ruta de la URL |
| **401** | Usuario, contraseña o mandante |
| Error de certificado | Sección A.3 |

</details>
