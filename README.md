# GCS_Semana2_Baseline_RamirezJuan

## Objetivo del proyecto

Este repositorio implementa un **depósito de elementos de configuración** para el proyecto
"Sistema de Turnos" (aplicación mínima de gestión de turnos de atención). El propósito
académico es demostrar cómo se organiza un repositorio de Gestión de Configuración de
Software (GCS), cómo se documenta una línea base (baseline) y cómo se controla un cambio
posterior a dicha línea base, garantizando reproducibilidad, auditabilidad y trazabilidad.

## Estructura del repositorio

```
/docs
  /SRS        -> Especificación de Requisitos de Software (SRS_v1.md)
  /SDD        -> Documento de Diseño de Software (SDD_v1.md)
/src          -> Código fuente mínimo (implementación "Hello baseline")
/tests        -> Pruebas básicas (placeholder)
/config       -> Archivo de configuración de ejemplo (no real)
/scripts      -> Scripts auxiliares
CHANGELOG.md  -> Historial de cambios relevantes
README.md     -> Este archivo
```

## Cómo ejecutar

Requisitos: Python 3.8+

```bash
python src/main.py
```

Salida esperada:

```
Hello baseline - Sistema de Turnos v1.0
Turno generado: T-001
```

Para ejecutar las pruebas básicas:

```bash
python -m unittest discover tests
```

## Cómo crear una línea base (baseline)

1. Verificar que `docs/SRS/SRS_v1.md` y `docs/SDD/SDD_v1.md` estén completos y revisados.
2. Verificar que el código en `/src` compile/ejecute correctamente y que las pruebas en
   `/tests` pasen.
3. Confirmar que `/config/config.example` refleje la configuración soportada.
4. Congelar el estado con un tag anotado:

   ```bash
   git tag -a v1.0 -m "Baseline v1.0: SRS+SDD approved + minimal build"
   git push origin v1.0
   ```

5. Crear un **Release v1.0** en GitHub indicando qué se incluye, qué está aprobado y cómo
   verificar la integridad de la línea base.
6. Cualquier cambio posterior a la línea base debe realizarse en una rama (`change/REQ-XXX`)
   y fusionarse mediante Pull Request, quedando registrado en `CHANGELOG.md`.

## Control de cambios posteriores a la línea base

Los cambios posteriores a `v1.0` se documentan en `CHANGELOG.md` y se realizan siguiendo
el flujo: rama `change/REQ-XXX` → commit → Pull Request/Merge → `main`.
