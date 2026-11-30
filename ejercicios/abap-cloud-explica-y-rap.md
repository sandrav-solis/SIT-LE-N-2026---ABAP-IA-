# ABAP Cloud: explica código y crea una app RAP

Conexión HTTP · 55 min · Funciona con GitHub Copilot, Codex y Claude Code

[⬅️ Volver al inicio](../README.md)

## Antes de empezar

Este ejercicio es para **conocer la herramienta**. Todo está listo: solo copia, pega, observa y experimenta.

| # | Paso | Tiempo |
| --- | --- | --- |
| 1 | [Conecta tu IA con ABAP Cloud](#paso-1-conecta-tu-ia-con-abap-cloud) | 20 min |
| 2 | [Explica código con IA](#paso-2-explica-código-con-ia) | 10 min |
| 3 | [Crea tu primera app RAP con IA](#paso-3-crea-tu-primera-app-rap-con-ia) | 25 min |

## Lo que necesitas

- VS Code con ABAP Development Tools y una destination **HTTP** ya conectada: [ABAP Development Tools for Visual Studio Code](https://developers.sap.com/tutorials/abap-environment-adt-vscode).
- Un sistema **SAP BTP ABAP environment** (o trial). Revisa la [disponibilidad de los trials](https://community.sap.com/t5/technology-blog-posts-by-sap/sap-trial-environments-current-availability/ba-p/14530369).
- Un usuario de desarrollo que pueda crear paquetes en `ZLOCAL`.
- Una IA: GitHub Copilot, Codex o Claude Code.

## Reglas del juego

- Usa un sistema de **desarrollo o aprendizaje**, nunca productivo. Si es de tu empresa o de un cliente, pide autorización antes de conectarle una IA.
- Cambia `###` por tus iniciales en todos los nombres y prompts. Ejemplo: `SSO`.
- Cuando la IA pida permiso para usar una herramienta, lee qué va a hacer antes de aceptar.
- Los bloques marcados con 💬 son prompts: cópialos completos con el botón de copiar.

El ADT MCP Server es experimental. Según SAP Help, las herramientas de este ejercicio no consumen AI Units, pero SAP solo da soporte a las herramientas MCP con licencia de Joule for Developers. Tu IA sí consume su propia cuota.

## Paso 1. Conecta tu IA con ABAP Cloud

*20 min · HTTP*

### 1.0 Crea tu paquete local

1. En VS Code ejecuta `ABAP: Create New ABAP Object...` y elige **Package**.
2. Nombre: `ZIA_###`. Super Package: `ZLOCAL`. Software Component: `ZLOCAL`.
3. Termina sin orden de transporte: los objetos de `ZLOCAL` no se transportan.

### 1.1 Activa el ADT MCP Server

1. En VS Code presiona `Ctrl+,` y busca `adt mcp`.
2. Marca **Enable ADT MCP Server**. El puerto por defecto es `2236`.
3. Si usas Codex o Claude Code, marca también **Enable Edit File tool**.
4. Deja activas las **Access Restrictions**. En *destinations* agrega solo tu sistema de desarrollo y en *packages-objectChanges* solo `ZIA_###`.
5. Recarga VS Code. Con la sesión iniciada debe aparecer **ADT MCP Server running**.

### 1.2 Conecta tu IA

Si todavía no la conectas, sigue **una** de estas guías hasta el paso 6 y regresa aquí:

| Si usas… | Abre esta guía |
|---|---|
| GitHub Copilot | [Conecta GitHub Copilot con SAP](../guias/github-copilot.md) |
| Codex | [Conecta Codex con SAP](../guias/codex.md) |
| Claude Code | [Conecta Claude Code con SAP](../guias/claude-code.md) |

Los prompts de este ejercicio son iguales para las tres.

### 1.3 Comprueba la conexión

💬 **Copia y pega en tu IA:**

```text
Usa el MCP de ADT para listar mis destinations. No crees ni modifiques nada.
```

> ✅ **Resultado esperado:** tu IA muestra el nombre de tu sistema. Si te pide permiso para usar la herramienta, revisa y acepta.

> ⚠️ **El token es una contraseña:** no lo compartas. Mantén VS Code abierto con la sesión iniciada.

## Paso 2. Explica código con IA

*10 min · Explain*

Vas a tomar código terminado y pedirle a tu IA que te lo explique. No tienes que cambiar nada.

### 2.1 Crea el objeto listo para usar

1. Ejecuta `ABAP: Create New ABAP Object...` y elige **Class**.
2. Nombre: `ZCL_IA_EXPLICA_###`. Paquete: `ZIA_###`.
3. Reemplaza todo con este código, cambia `###` y activa con `Ctrl+F3`.

```abap
CLASS zcl_ia_explica_### DEFINITION
  PUBLIC
  FINAL
  CREATE PUBLIC.

  PUBLIC SECTION.
    INTERFACES if_oo_adt_classrun.

  PRIVATE SECTION.
    TYPES: BEGIN OF ty_curso,
             titulo     TYPE string,
             modalidad  TYPE string,
             asistentes TYPE i,
           END OF ty_curso.
    TYPES ty_cursos TYPE STANDARD TABLE OF ty_curso WITH EMPTY KEY.
ENDCLASS.

CLASS zcl_ia_explica_### IMPLEMENTATION.

  METHOD if_oo_adt_classrun~main.
    DATA(lt_cursos) = VALUE ty_cursos(
      ( titulo = `ABAP Cloud`  modalidad = `En linea`   asistentes = 40 )
      ( titulo = `RAP`         modalidad = `Presencial` asistentes = 25 )
      ( titulo = `CDS Views`   modalidad = `En linea`   asistentes = 35 )
      ( titulo = `ABAP Unit`   modalidad = `Presencial` asistentes = 15 ) ).

    DATA(lv_total) = REDUCE i( INIT lv_suma = 0
                               FOR ls_item IN lt_cursos
                               NEXT lv_suma = lv_suma + ls_item-asistentes ).

    SORT lt_cursos BY asistentes DESCENDING.

    LOOP AT lt_cursos INTO DATA(ls_curso).
      DATA(lv_nivel) = COND string( WHEN ls_curso-asistentes >= 35 THEN `Alta`
                                    WHEN ls_curso-asistentes >= 20 THEN `Media`
                                    ELSE `Baja` ).
      out->write( |{ ls_curso-titulo }: { ls_curso-asistentes } ({ lv_nivel })| ).
    ENDLOOP.

    out->write( |Total: { lv_total }| ).
  ENDMETHOD.

ENDCLASS.
```

### 2.2 Pide la explicación

💬 **Copia y pega en tu IA:**

```text
Usa el MCP de ADT para leer la clase ZCL_IA_EXPLICA_### en mi destination.
No uses abap_explain_object y no modifiques nada.
Explícame en español, en máximo 8 líneas, qué hace y qué va a mostrar.
```

> ✅ **Resultado esperado:** explica que hay una lista de cuatro cursos, que suma los asistentes, los ordena de mayor a menor y asigna un nivel a cada uno.

Pedimos no usar `abap_explain_object` porque esa herramienta requiere Joule y consume AI Units. Así, quien explica es tu propia IA.

### 2.3 Experimenta con la explicación

Prueba uno por uno y observa cómo cambia la respuesta.

💬 **Copia y pega en tu IA:**

```text
Explícame ZCL_IA_EXPLICA_### como si fuera mi primera semana en ABAP.
```

💬 **Copia y pega en tu IA:**

```text
Explícame solo la expresión REDUCE de ZCL_IA_EXPLICA_###, paso a paso y con los valores reales.
```

💬 **Copia y pega en tu IA:**

```text
Haz una tabla con cada curso de ZCL_IA_EXPLICA_###, sus asistentes y el nivel que le corresponde.
```

### 2.4 Compruébalo

Abre la clase y presiona `F5` para ejecutarla en la consola. Debes ver:

```text
ABAP Cloud: 40 (Alta)
CDS Views: 35 (Alta)
RAP: 25 (Media)
ABAP Unit: 15 (Baja)
Total: 115
```

> ✅ **Resultado esperado:** la explicación de tu IA coincide con la ejecución. ¡Acabas de leer código ajeno con ayuda de la IA!

## Paso 3. Crea tu primera app RAP con IA

*25 min · Create*

Tu IA va a usar el generador oficial de SAP, **OData UI Service from Scratch**, para crear una app Fiori completa a partir de tu descripción.

### 3.1 Descubre los generadores

💬 **Copia y pega en tu IA:**

```text
Usa el MCP de ADT para listar los generadores RAP disponibles para mi paquete ZIA_###. No generes nada todavía.
```

> ✅ **Resultado esperado:** en la lista aparece **OData UI Service from Scratch**.

### 3.2 Genera la app

💬 **Copia y pega en tu IA:**

```text
Genera un servicio RAP con el generador "OData UI Service from Scratch" usando el MCP de ADT.

- Paquete: ZIA_### en mi destination activa.
- Componente de software ZLOCAL: no requiere orden de transporte.
- Una sola entidad raíz: Curso. Sin entidades hijas.
- Llave: CursoUUID, generada automáticamente por el sistema.
- Campos:
  - Titulo: texto de 60 caracteres
  - Modalidad: texto de 20 caracteres
  - Asistentes: número entero
  - FechaInicio: fecha
- Servicio: OData V4 UI, managed y con draft.
- Genera tablas de base de datos del ABAP Dictionary.
- Todos los nombres deben llevar el sufijo ###.

Consulta primero el esquema del generador, muéstrame los nombres de los objetos
y espera mi OK antes de generar.
```

Lee los nombres propuestos y, si todo está bien, responde:

💬 **Copia y pega en tu IA:**

```text
OK. Genera los objetos, actívalos y dame la lista con el tipo de cada uno.
```

> ✅ **Resultado esperado:** tu IA lista, entre otros, tablas, vistas CDS, behavior definitions, una service definition y un service binding. Los nombres pueden variar.

### 3.3 Publica y abre la app

1. En el Explorer actualiza `ZIA_###` y abre el **service binding** generado.
2. Haz clic en **Publish**, arriba del editor, y espera a que cambie a **Unpublish**.
3. Haz clic en **Preview**, elige la entidad **Curso** y abre el navegador.
4. En la app elige **Create**, captura este registro y guarda:

| Título | Modalidad | Asistentes | Fecha de inicio |
| --- | --- | --- | --- |
| ABAP Cloud | En linea | 40 | 04.12.2026 |
| RAP | Presencial | 25 | 05.12.2026 |

> ✅ **Resultado esperado:** el curso aparece en la lista. Si no lo ves, presiona **Go**. Agrega el segundo, edita uno y bórralo.

### 3.4 Experimenta

Envía uno, actualiza la app y observa el cambio.

💬 **Copia y pega en tu IA:**

```text
Explícame los objetos RAP del paquete ZIA_###: qué hace cada uno y cómo se conectan. No modifiques nada.
```

💬 **Copia y pega en tu IA:**

```text
En la app de Curso del paquete ZIA_###, cambia las etiquetas a "Título del curso" y "Fecha de inicio". Activa y dime qué objeto modificaste.
```

💬 **Copia y pega en tu IA:**

```text
En la lista de Curso, muestra primero Titulo, luego FechaInicio, Modalidad y Asistentes. Activa.
```

💬 **Copia y pega en tu IA:**

```text
Agrega una validación al guardar un Curso: Asistentes debe ser mayor que cero. Si no, muestra un mensaje claro. Activa y dime cómo probarla.
```

> ✅ **Resultado esperado:** **¡Lo lograste!** Explicaste una clase y creaste una app RAP con la IA de tu preferencia. Para limpiar, despublica el servicio y borra los objetos de `ZIA_###`.

> ⚠️ **Plan B, sin IA:** el mismo generador está en VS Code. Síguelo en el [video de SAP: RAP Generator in VS Code](https://www.youtube.com/watch?v=M-1OB1BVqZs) con los mismos campos.

## Solución de problemas y recursos

| Si pasa esto | Haz esto |
| --- | --- |
| La IA no ve las herramientas | Confirma que VS Code está abierto, con sesión iniciada y el MCP corriendo. Reinicia tu IA. En Copilot, usa el modo Agent. |
| Error 401 o no autorizado | El token cambió al reiniciar VS Code. Abre una conversación nueva y confirma que usas el puente o el script de la guía, que leen el token vigente. |
| El paquete no está permitido | Revisa el paquete en las Access Restrictions del paso 1.1. |
| La IA lee pero no edita | Activa **Enable Edit File tool**, o pega tú el código y actívalo con `Ctrl+F3`. |
| No aparece el generador | Pide “lista los generadores disponibles” y confirma el paquete. Si tu sistema no lo ofrece, usa el plan B del paso 3. |
| El generador rechaza un nombre | Usa solo letras y números en `###` y pide a la IA nombres más cortos. |
| No aparece Preview | Activa todos los objetos, publica el service binding y actualiza el editor. |
| El trial no está disponible | Guarda este enlace y mira mientras tanto los videos de abajo. |

## Para seguir aprendiendo

- [RAP130 de SAP](https://github.com/SAP-samples/abap-platform-rap130): este ejercicio sigue su flujo
- [ABAP Development Tools for Visual Studio Code](https://developers.sap.com/tutorials/abap-environment-adt-vscode)
- [Enable the ADT MCP Server](https://developers.sap.com/tutorials/abap-dev-adt-mcp-server-tools/)
- [SAP Help: herramientas MCP](https://help.sap.com/docs/abap-cloud/abap-development-tools-for-visual-studio-code/mcp-tools)
- [Documentación de MCP en Codex](https://developers.openai.com/codex/mcp)
- [Documentación de MCP en Claude Code](https://code.claude.com/docs/en/mcp)
- [Video: Agentic Loop con Joule y el ADT MCP Server](https://www.youtube.com/watch?v=xg0Dt1oBdgs)
- [Video: RAP Generator en VS Code](https://www.youtube.com/watch?v=M-1OB1BVqZs)

La lógica de la clase se ejecutó en un simulador local. El ejercicio no se ha ejecutado en un sistema ABAP Cloud, porque el trial no estaba disponible al prepararlo.

[⬅️ Volver al inicio](../README.md)
