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
## Declaración de uso de IA

Completa esta sección al final del examen:

- **Modelo y proveedor:** (por ejemplo: el modelo y el servicio que usaste en OpenCode)
- **Qué hizo la IA:** ...
- **Qué hice yo:** ...
