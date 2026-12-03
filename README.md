# ABAP + IA: Desarrolla más, escribe menos 🚀

[Presentación en PDF] (https://github.com/sandrav-solis/SIT-LE-N-2026---ABAP-IA-/blob/main/ABAP-IA-SIT-Leon-2026.pdf)

Materiales de la charla en **SAP Inside Track México · León 2026**.

Aquí no vienes a arreglar nada: vienes a **conectar tu IA, copiar, pegar y experimentar**. 😄

## 🗺️ ¿Por dónde empiezo?

```mermaid
flowchart LR
    A["1. Prepara tu equipo"] --> B["2. Configura tu IA"]
    B --> C["3. Comprueba la conexión"]
    C --> D["4. Haz tu ejercicio"]
    D --> E["5. Experimenta"]
```

> **Primero la guía, después el ejercicio.** Si saltas directo al ejercicio, tu IA no va a poder ver tu sistema SAP.

## 1️⃣ Prepara tu equipo

- [Visual Studio Code](https://code.visualstudio.com/) con la extensión **ABAP Development Tools** de SAP.
- **Una** IA: GitHub Copilot, Codex o Claude Code. Revisa que tu plan la incluya.
- **Python 3**, solo si vas a usar Codex o Claude Code.
- Un sistema ABAP de **desarrollo o aprendizaje**:
  - **S/4HANA 2025 o superior**, por RFC. También necesitas SAP GUI.
  - **SAP BTP ABAP environment** o trial, por HTTP:
  - [Create an SAP BTP ABAP Environment Trial User](https://developers.sap.com/tutorials/abap-environment-trial-onboarding)
  - [Revisa la disponibilidad de los trials](https://community.sap.com/t5/technology-blog-posts-by-sap/sap-trial-environments-current-availability/ba-p/14530369).

¿No tienes sistema todavía? Las guías explican cómo crear tu cuenta trial. Mientras tanto, mira los [videos](#-videos).

## 2️⃣ Configura tu IA

Elige **una** guía y síguela en orden:

| Si usas… | Abre esta guía |
|---|---|
| GitHub Copilot | 📘 [Conecta GitHub Copilot con SAP](guias/github-copilot.md) |
| Codex | 📗 [Conecta Codex con SAP](guias/codex.md) |
| Claude Code | 📙 [Conecta Claude Code con SAP](guias/claude-code.md) |

Cada guía te lleva por: cuenta trial, conexión a SAP, instalación de la IA, MCP de SAP y reglas para tu agente. Si ya tienes sistema, salta los pasos 2 y 3. El anexo de servidores de la comunidad es opcional y **no** se usa en los ejercicios.

## 3️⃣ Comprueba la conexión

Con VS Code abierto y la sesión de SAP iniciada, pega esto en tu IA:

```text
Usa el MCP de ADT para listar mis destinations. No crees ni modifiques nada.
```

✅ Si responde con el nombre de tu sistema, sigue al paso 4.
❌ Si no, regresa a tu guía, a la sección "Si algo no funciona".

## 4️⃣ Haz tu ejercicio

Elige según tu sistema. Los prompts son los mismos con cualquiera de las tres IA.

| Tu sistema | Ejercicio | Qué vas a hacer | Tiempo |
|---|---|---|---|
| S/4HANA (RFC) | 🟢 [Explica código y crea un ALV](ejercicios/s4hana-explica-y-alv.md) | Explicar un programa y crear un **ALV** | 40 min |
| ABAP Cloud (HTTP) | 🔵 [Explica código y crea una app RAP](ejercicios/abap-cloud-explica-y-rap.md) | Explicar una clase y crear una **app RAP** | 55 min |

Antes de empezar:

1. Cambia `###` por tus iniciales en todos los nombres y prompts.
2. Como ya conectaste tu IA, del paso 1 del ejercicio revisa solo las **Access Restrictions**. En ABAP Cloud, crea además tu paquete (1.0).
3. Lee lo que la IA va a hacer **antes** de aceptar.

## 5️⃣ Experimenta

Cada ejercicio termina con prompts para jugar. Cuando los acabes, inventa los tuyos. Esta es la receta:

| Parte | Ejemplo |
|---|---|
| **Objetivo** | Agrega una columna al ALV `ZIA_ALV_###` |
| **Contexto** | ABAP estándar, paquete `$TMP` |
| **Reglas** | La columna muestra Alta, Media o Baja según los asistentes |
| **Límites** | No toques otros objetos ni crees órdenes de transporte |
| **Validación** | Verifica la sintaxis y activa |
| **Salida** | Primero el plan, máximo 10 líneas. Espera mi OK. |

Y trabaja **por fases**: analiza → diseña → construye → prueba → cierra.

## 🔒 Reglas de oro

- Solo **desarrollo o aprendizaje**. Nunca productivo.
- No conectes una IA al sistema de tu empresa o de un cliente **sin autorización**.
- No compartas contraseñas, tokens ni datos reales con la IA.
- El ADT MCP Server es **experimental**. SAP da soporte a sus herramientas MCP con licencia de Joule for Developers.
- La IA se equivoca: **tú revisas y tú decides**.

## 🎬 Videos

De SAP Developers:

- [SAP CodeJam en México - ABAP Cloud + Joule en acción - Mundo Abaper - Sandra Solís](https://youtu.be/vyEm1M_3AGg?si=h-q9qd6FmoNyP1j4) ⭐ empieza por este
- [Joule For Developers by Dominica SAP Developers](https://www.youtube.com/watch?v=6JeU5PW5y6I&list=PL6RpkC85SLQC3HBShmlMaPu_nL--4f20z&index=33)
- [Agentic Loop con Joule y el ADT MCP Server](https://www.youtube.com/watch?v=xg0Dt1oBdgs) 
- [Explicar código con Joule](https://www.youtube.com/watch?v=DpJmJO6LaKc)
- [Crear ABAP Unit con Joule](https://www.youtube.com/watch?v=KQh036sLdbQ)
- [Chat de documentación](https://www.youtube.com/watch?v=JMAbJDoYy-k)
- [Generador RAP en VS Code](https://www.youtube.com/watch?v=M-1OB1BVqZs)
- [Autocompletado predictivo](https://www.youtube.com/watch?v=pCZye3cYYME)

## 📚 Para seguir aprendiendo

- [RAP130: apps Fiori con ABAP Cloud y agentes de IA](https://github.com/SAP-samples/abap-platform-rap130)
- [Tutorial: ABAP Development Tools for VS Code](https://developers.sap.com/tutorials/abap-environment-adt-vscode)
- [Tutorial: Enable the ADT MCP Server](https://developers.sap.com/tutorials/abap-dev-adt-mcp-server-tools/)
- [SAP Help: herramientas MCP de ADT](https://help.sap.com/docs/abap-cloud/abap-development-tools-for-visual-studio-code/mcp-tools)

## ℹ️ Nota

Los ejercicios se validaron parcialmente en un simulador local y aún no se han ejecutado completos en un sistema SAP. Los menús y nombres de herramientas pueden cambiar según tu versión. ¿Encontraste algo distinto? Abre un **Issue** y lo mejoramos juntos.

---

**¿Qué le vas a pedir tú a la IA el lunes?** 😉
