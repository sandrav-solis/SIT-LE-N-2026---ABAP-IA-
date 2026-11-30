# S/4HANA: explica código y crea un ALV

Conexión RFC · 40 min · Funciona con GitHub Copilot, Codex y Claude Code

[⬅️ Volver al inicio](../README.md)

## Antes de empezar

Este ejercicio es para **conocer la herramienta**. Todo está listo: solo copia, pega, observa y experimenta.

| # | Paso | Tiempo |
| --- | --- | --- |
| 1 | [Conecta tu IA con S/4HANA](#paso-1-conecta-tu-ia-con-s4hana) | 15 min |
| 2 | [Explica código con IA](#paso-2-explica-código-con-ia) | 10 min |
| 3 | [Crea tu primer ALV con IA](#paso-3-crea-tu-primer-alv-con-ia) | 15 min |

## Lo que necesitas

- VS Code con ABAP Development Tools y una destination **RFC** ya conectada: [ABAP Development Tools for Visual Studio Code](https://developers.sap.com/tutorials/abap-environment-adt-vscode).
- SAP GUI con tu sistema en SAP Logon.
- **S/4HANA 2025 o superior**, según el tutorial de SAP. RAP130 también lista S/4HANA Cloud Private Edition 2021, 2022 y 2023 para desarrollo con agentes. Versiones anteriores no se consideran en este ejercicio.
- Un usuario de desarrollo que pueda crear objetos locales en `$TMP`.
- Una IA: GitHub Copilot, Codex o Claude Code.

## Reglas del juego

- Usa un sistema de **desarrollo o aprendizaje**, nunca productivo. Si es de tu empresa o de un cliente, pide autorización antes de conectarle una IA.
- Cambia `###` por tus iniciales en todos los nombres y prompts. Ejemplo: `SSO`.
- Cuando la IA pida permiso para usar una herramienta, lee qué va a hacer antes de aceptar.
- Los bloques marcados con 💬 son prompts: cópialos completos con el botón de copiar.

El ADT MCP Server es experimental. Según SAP Help, las herramientas de este ejercicio no consumen AI Units, pero SAP solo da soporte a las herramientas MCP con licencia de Joule for Developers. Tu IA sí consume su propia cuota.

## Paso 1. Conecta tu IA con S/4HANA

*15 min · RFC*

### 1.1 Activa el ADT MCP Server

1. En VS Code presiona `Ctrl+,` y busca `adt mcp`.
2. Marca **Enable ADT MCP Server**. El puerto por defecto es `2236`.
3. Si usas Codex o Claude Code, marca también **Enable Edit File tool**.
4. Deja activas las **Access Restrictions**. En *destinations* agrega solo tu sistema de desarrollo y en *packages-objectChanges* solo `$TMP`.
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

1. En SAP GUI abre la `SE38` y crea `ZIA_EXPLICA_###` como **programa ejecutable**.
2. Guárdalo como **objeto local** (`$TMP`).
3. Reemplaza todo con este código, cambia `###` y activa con `Ctrl+F3`.

```abap
REPORT zia_explica_###.

TYPES: BEGIN OF ty_curso,
         titulo     TYPE string,
         modalidad  TYPE string,
         asistentes TYPE i,
       END OF ty_curso.
TYPES ty_cursos TYPE STANDARD TABLE OF ty_curso WITH EMPTY KEY.

START-OF-SELECTION.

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
    WRITE / |{ ls_curso-titulo }: { ls_curso-asistentes } ({ lv_nivel })|.
  ENDLOOP.

  WRITE / |Total: { lv_total }|.
```

### 2.2 Pide la explicación

💬 **Copia y pega en tu IA:**

```text
Usa el MCP de ADT para leer el programa ZIA_EXPLICA_### en mi destination.
No uses abap_explain_object y no modifiques nada.
Explícame en español, en máximo 8 líneas, qué hace y qué va a mostrar.
```

> ✅ **Resultado esperado:** explica que hay una lista de cuatro cursos, que suma los asistentes, los ordena de mayor a menor y asigna un nivel a cada uno.

Pedimos no usar `abap_explain_object` porque esa herramienta requiere Joule y consume AI Units. Así, quien explica es tu propia IA.

### 2.3 Experimenta con la explicación

Prueba uno por uno y observa cómo cambia la respuesta.

💬 **Copia y pega en tu IA:**

```text
Explícame ZIA_EXPLICA_### como si fuera mi primera semana en ABAP.
```

💬 **Copia y pega en tu IA:**

```text
Explícame solo la expresión REDUCE de ZIA_EXPLICA_###, paso a paso y con los valores reales.
```

💬 **Copia y pega en tu IA:**

```text
Haz una tabla con cada curso de ZIA_EXPLICA_###, sus asistentes y el nivel que le corresponde.
```

### 2.4 Compruébalo

En la `SE38`, ejecuta `ZIA_EXPLICA_###` con `F8`. Debes ver estas líneas, además del título de la lista:

```text
ABAP Cloud: 40 (Alta)
CDS Views: 35 (Alta)
RAP: 25 (Media)
ABAP Unit: 15 (Baja)
Total: 115
```

> ✅ **Resultado esperado:** la explicación de tu IA coincide con la ejecución. ¡Acabas de leer código ajeno con ayuda de la IA!

## Paso 3. Crea tu primer ALV con IA

*15 min · Create*

Ahora la IA escribe. El reporte usa datos de ejemplo en memoria: no lee ni modifica tablas de tu sistema.

### 3.1 Pide el reporte

💬 **Copia y pega en tu IA:**

```text
Usa el MCP de ADT para crear el reporte ejecutable ZIA_ALV_### en el paquete $TMP,
sin orden de transporte. Debe mostrar un ALV con CL_SALV_TABLE.

Datos de ejemplo en una tabla interna, sin leer tablas de la base de datos:
ABAP Cloud, En linea, 40
RAP, Presencial, 25
CDS Views, En linea, 35
ABAP Unit, Presencial, 15

Columnas: Curso, Modalidad y Asistentes.
Incluye: todas las funciones estándar, filas alternadas, columnas optimizadas
y el encabezado "Cursos SAP Inside Track".
Verifica la sintaxis y activa. No crees ningún otro objeto.
```

> ✅ **Resultado esperado:** tu IA crea el reporte, revisa la sintaxis, lo activa y te resume lo que hizo.

> ⚠️ **Si tu IA no puede crear programas en tu release:** créalo vacío en la SE38 como programa ejecutable y objeto local, y vuelve a enviar el prompt cambiando “crear” por “editar”. También puedes pegar el código del paso 3.4.

### 3.2 Ejecútalo

En SAP GUI abre la transacción `SE38`, escribe `ZIA_ALV_###` y presiona `F8`.

| Curso | Modalidad | Asistentes |
| --- | --- | --- |
| ABAP Cloud | En linea | 40 |
| RAP | Presencial | 25 |
| CDS Views | En linea | 35 |
| ABAP Unit | Presencial | 15 |

> ✅ **Resultado esperado:** ves un ALV con cuatro filas, barra de funciones y encabezado. Prueba ordenar, filtrar y exportar.

### 3.3 Experimenta

Envía uno, vuelve a ejecutar y observa el cambio.

💬 **Copia y pega en tu IA:**

```text
En ZIA_ALV_###, ordena por Asistentes de mayor a menor y muestra el total de esa columna. Activa.
```

💬 **Copia y pega en tu IA:**

```text
En ZIA_ALV_###, agrega un subtotal de Asistentes por Modalidad. Activa.
```

💬 **Copia y pega en tu IA:**

```text
En ZIA_ALV_###, agrega una pantalla de selección con un parámetro opcional para filtrar por Modalidad. Activa.
```

💬 **Copia y pega en tu IA:**

```text
Explícame en 5 líneas qué cambiaste en ZIA_ALV_### y qué clases de SALV usaste.
```

### 3.4 El código listo, por si lo necesitas

Tu IA puede escribirlo distinto. Este es un ejemplo completo del paso 3.1.

```abap
REPORT zia_alv_###.

TYPES: BEGIN OF ty_curso,
         titulo     TYPE c LENGTH 30,
         modalidad  TYPE c LENGTH 15,
         asistentes TYPE i,
       END OF ty_curso.
TYPES ty_cursos TYPE STANDARD TABLE OF ty_curso WITH EMPTY KEY.

START-OF-SELECTION.

  DATA(gt_cursos) = VALUE ty_cursos(
    ( titulo = 'ABAP Cloud' modalidad = 'En linea'   asistentes = 40 )
    ( titulo = 'RAP'        modalidad = 'Presencial' asistentes = 25 )
    ( titulo = 'CDS Views'  modalidad = 'En linea'   asistentes = 35 )
    ( titulo = 'ABAP Unit'  modalidad = 'Presencial' asistentes = 15 ) ).

  TRY.
      cl_salv_table=>factory(
        IMPORTING r_salv_table = DATA(go_alv)
        CHANGING  t_table      = gt_cursos ).

      go_alv->get_functions( )->set_all( abap_true ).
      go_alv->get_display_settings( )->set_striped_pattern( abap_true ).
      go_alv->get_display_settings( )->set_list_header( 'Cursos SAP Inside Track' ).

      DATA(go_columnas) = go_alv->get_columns( ).
      go_columnas->set_optimize( abap_true ).
      go_columnas->get_column( 'TITULO' )->set_long_text( 'Curso' ).
      go_columnas->get_column( 'MODALIDAD' )->set_long_text( 'Modalidad' ).
      go_columnas->get_column( 'ASISTENTES' )->set_long_text( 'Asistentes' ).

      go_alv->display( ).

    CATCH cx_salv_msg cx_salv_not_found INTO DATA(gx_error).
      MESSAGE gx_error->get_text( ) TYPE 'I'.
  ENDTRY.
```

> ✅ **Resultado esperado:** **¡Lo lograste!** Explicaste un programa y creaste un ALV con la IA de tu preferencia. Para limpiar, borra tus dos programas `ZIA_..._###`.

## Solución de problemas y recursos

| Si pasa esto | Haz esto |
| --- | --- |
| La IA no ve las herramientas | Confirma que VS Code está abierto, con sesión iniciada y el MCP corriendo. Reinicia tu IA. En Copilot, usa el modo Agent. |
| Error 401 o no autorizado | El token cambió al reiniciar VS Code. Abre una conversación nueva y confirma que usas el puente o el script de la guía, que leen el token vigente. |
| El paquete no está permitido | Revisa el paquete en las Access Restrictions del paso 1.1. |
| La IA lee pero no edita | Activa **Enable Edit File tool**, o pega tú el código y actívalo con `Ctrl+F3`. |
| Mi sistema no aparece al conectar por RFC | Debe existir en SAP Logon. Revisa también la VPN y el servicio `/sap/bc/adt` con Basis. |
| El programa muestra error de versión de lenguaje | Este ejercicio usa ABAP estándar, porque `WRITE` y SALV en pantalla no son parte de ABAP Cloud. Crea los programas en la SE38. |
| La IA propone una orden de transporte | Recházala y responde: “Usa solo $TMP, sin orden de transporte”. |

## Para seguir aprendiendo

- [ABAP Development Tools for Visual Studio Code](https://developers.sap.com/tutorials/abap-environment-adt-vscode)
- [Enable the ADT MCP Server](https://developers.sap.com/tutorials/abap-dev-adt-mcp-server-tools/)
- [SAP Help: herramientas MCP](https://help.sap.com/docs/abap-cloud/abap-development-tools-for-visual-studio-code/mcp-tools)
- [Documentación de MCP en Codex](https://developers.openai.com/codex/mcp)
- [Documentación de MCP en Claude Code](https://code.claude.com/docs/en/mcp)
- [Video: Agentic Loop con Joule y el ADT MCP Server](https://www.youtube.com/watch?v=xg0Dt1oBdgs)

El código se revisó con abaplint y la lógica del paso 2 se ejecutó en un simulador local. El ejercicio no se ha ejecutado en un sistema S/4HANA.

[⬅️ Volver al inicio](../README.md)
