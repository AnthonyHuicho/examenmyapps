# Bitácora de IA

Esta bitácora registra cómo trabajaste con el agente durante el laboratorio: qué le pediste, qué propuso, qué decidiste y cómo lo comprobaste. No se evalúa cuánto código escribió la IA, sino tu criterio: por qué aceptaste, rechazaste o ajustaste cada propuesta. Agrega una entrada por cada paso del laboratorio, otra cada vez que deshagas un cambio del agente y otra por cada error que detectes.

## Plantilla

Copia este bloque para cada entrada nueva:

```markdown
### Entrada N

- **Fecha:** AAAA-MM-DD
- **Paso del laboratorio:** (por ejemplo: memoria del proyecto, plan, RED de devolver, GREEN de devolver, error detectado)
- **Prompt clave (literal):**
  > Pega aquí el prompt exacto que usaste.
- **Qué propuso el agente:** resumen en una o dos líneas.
- **Decisión:** aceptado / rechazado / ajustado. Por qué: ...
- **Cómo lo verifiqué:** tests (`python -m pytest`), reporte (`python reporte.py`), lectura del cambio...
```

## Ejemplo

### Entrada 1 — Memoria del proyecto (28/11/2026)

**Prompt literal**
> tu seras mi agente

**Propuesta del agente.** Codex propuso crear AGENTS.md desde PowerShell después de que Windows no reconociera el comando opencode.

**Decisión.** Elegí continuar con Codex. Conservé la regla de guardar el RED antes del GREEN porque quiero que el historial muestre que cada test falló antes de implementar la función.

**Verificación.** Ejecuté `py -m pytest` y obtuve `10 passed in 0.06s`. Con `py reporte.py` vi las columnas pendientes. Después ejecuté `Get-Content -Encoding utf8 AGENTS.md` y revisé las reglas guardadas.


### Entrada 2 — Revisión del plan TDD (28/11/2026)

**Prompt clave (literal)**

> Propón un plan sin código para implementar `devolver` y `calcular_multa` con TDD, una función a la vez. Indica qué probarías para cada regla del docstring, incluidos los casos límite, y en qué orden harías los commits RED y GREEN. Espera mi revisión antes de implementar.

**Qué propuso el agente.** Empezar con los tests de `devolver`, guardar el RED e implementar la función para llegar a GREEN. Después, repetir el ciclo con `calcular_multa`, cubriendo el préstamo activo, los días de atraso y el tope de 1000 céntimos.

**Decisión.** Acepto empezar por `devolver`. Quiero comprobar por separado que guarda la fecha y que retorna el préstamo correcto, porque la función podría guardar el cambio y aun así devolver `None`. Para la multa, acepto probar 19, 20 y 21 días porque permiten verificar cuándo se alcanza el máximo y que el importe deja de crecer.

**Cómo lo verifiqué.** Revisé que el plan incluyera los dos errores de `devolver`. Para el tope de la multa, comprobé los valores esperados: a 50 céntimos por día, 19 días dan 950 céntimos, 20 dan 1000 y 21 siguen dando 1000 por el máximo establecido.

### Entrada 3 — RED y GREEN de devolver (28/11/2026)

**Prompt clave (fragmento literal)**

> Quiero comprobar por separado que guarda la fecha y que retorna el préstamo correcto, porque la función podría guardar el cambio y aun así devolver `None`.

**Qué propuso el agente.** Escribir cuatro tests: guardar la fecha en el préstamo elegido, retornar ese mismo préstamo, rechazar un ID inexistente y rechazar una segunda devolución conservando la fecha original.

**Decisión.** Al principio ejecuté pytest y seguían apareciendo solo 10 tests. Revisé el archivo y vi que había agregado el import, pero faltaban los cuatro tests. Los agregué y corregí el commit RED antes de implementar la función.

**Cómo lo verifiqué.** Pytest recogió 14 casos. Los cuatro nuevos fallaron con `NotImplementedError` y los diez originales pasaron. Guardé ese RED en `9c07945`. Después implementé `devolver`, revisé el diff y obtuve `14 passed in 0.04s`. Guardé el GREEN en `ef4bb76`.

### Entrada 4 — Fallo al preparar las pruebas de multa (28/11/2026)

**Mensaje al agente (fragmento literal de la salida)**

> E   NameError: name 'timedelta' is not defined

**Qué propuso el agente.** Agregar el import de `timedelta` y ejecutar las pruebas con un filtro más preciso. El filtro `-k dias_de_atraso` también había seleccionado siete casos de multa que contenían esas palabras en su nombre.

**Decisión.** Corregí el import y conservé los valores esperados. El `NameError` ocurría al preparar las fechas, así que esa ejecución todavía no demostraba que la función pendiente causara los fallos.

**Cómo lo verifiqué.** Ejecuté `py -m pytest -k calcular_multa --tb=short`. Los ocho casos llegaron a `calcular_multa` y fallaron con `NotImplementedError`. Así confirmé el RED de la multa.

### Entrada 5 — Error en dias_de_atraso (28/11/2026)

**Mensaje al agente (fragmentos literales de la salida)**

> E   assert 1 == 0
>
> E   assert 2 == 1

**Qué propuso el agente.** Probar directamente el día del vencimiento y el día siguiente. En el reporte, Lucía figuraba con un día de atraso al devolver el libro en la fecha límite, y Carlos figuraba con dos al devolverlo un día después.

**Decisión.** Guardé los dos casos que reproducían el error en el commit `33f8f09`. Corregí `dias_de_atraso` porque tanto el reporte como la multa dependen de ese cálculo. La resta de fechas ya daba los días transcurridos y el `+ 1` agregaba un día de más.

**Cómo lo verifiqué.** Ejecuté `py -m pytest -k "not calcular_multa" --tb=short` y obtuve `16 passed, 8 deselected`. Volví a ejecutar el reporte: Lucía pasó a 0 días, Carlos a 1 y Rosa a 32. Guardé la corrección en `de76342`.

### Entrada 6 — GREEN de calcular_multa (28/11/2026)

**Mensaje al agente (fragmento literal de la salida)**

> 24 passed in 0.06s

**Qué propuso el agente.** Validar que el préstamo estuviera devuelto, obtener los días con `dias_de_atraso` y aplicar la tarifa y el máximo definidos en el proyecto.

**Decisión.** Utilicé las constantes existentes para calcular en céntimos enteros. Conservé los casos de 19, 20 y 21 días para comprobar el importe antes del tope, al alcanzarlo y después de superarlo.

**Cómo lo verifiqué.** Pasaron los 24 tests. Con `py reporte.py` comprobé que Lucía pagaba S/ 0.00, Carlos S/ 0.50 y Rosa S/ 10.00 pese a sus 32 días de atraso. Con `git diff -- prestamos.py` revisé que este último cambio correspondiera únicamente a `calcular_multa`.

## Declaración de uso de IA

- **Modelo y proveedor:** Codex, basado en GPT-6, de OpenAI. Lo usé desde ChatGPT.
- **Qué hizo la IA:** propuso el plan TDD, redactó los tests y las implementaciones, me ayudó a interpretar los errores de pytest y me apoyó en la redacción de esta bitácora a partir de las salidas que compartí.
- **Qué hice yo:** revisé el plan y pedí comprobar por separado la fecha guardada y el préstamo retornado. Edité los archivos en mi PC, ejecuté los tests y el reporte, contrasté los resultados con los docstrings y usé Git para registrar las etapas del trabajo.

