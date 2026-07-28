# Documento de Diseño de Software (SDD) — v1.0

**Proyecto:** Sistema de Turnos
**Versión del documento:** 1.0
**Estado:** Aprobado (línea base v1.0)

## 1. Propósito

Describir el diseño técnico mínimo del Sistema de Turnos que satisface los requisitos
definidos en `SRS_v1.md`.

## 2. Arquitectura simple

La aplicación es un script único de consola (arquitectura monolítica mínima), compuesto
por un solo componente lógico que mantiene el estado de la cola en memoria durante la
ejecución.

```
+---------------------------+
|         main.py           |
|  (Sistema de Turnos)      |
|                            |
|  - generar_turno()        |
|  - turno_actual()         |
|  - avanzar_turno()        |
|  - turnos_pendientes()    |
+---------------------------+
```

## 3. Componentes

- **Módulo Turnos (`src/main.py`)**: contiene la lógica de generación de identificadores
  de turno, la cola de espera y las operaciones de consulta/avance.

## 4. Decisiones técnicas

- **Lenguaje:** Python 3, por su simplicidad y ausencia de dependencias externas, adecuado
  para un ejercicio académico centrado en gestión de configuración (no en complejidad de
  código).
- **Persistencia:** en memoria (lista/estructura simple). No se usa base de datos en esta
  versión, ya que el foco de la práctica es la trazabilidad de configuración, no el
  almacenamiento de datos.
- **Configuración:** parámetros ajustables (ej. prefijo de turno) se documentan en
  `config/config.example`, siguiendo el principio de configuración externa y controlada.

## 5. Trazabilidad con el SRS

| Requisito | Componente/función que lo satisface |
|-----------|--------------------------------------|
| REQ-001 | `generar_turno()` |
| REQ-002 | `turno_actual()` |
| REQ-003 | `avanzar_turno()` |
| REQ-004 | `turnos_pendientes()` |
| RNF-001 | Implementación en memoria, sin I/O bloqueante |
| RNF-002 | Repositorio Git con tags y releases |

## 6. Historial de versiones del documento

| Versión | Fecha | Cambio |
|---------|-------|--------|
| 1.0 | 2026-07-27 | Versión inicial, aprobada como parte de la línea base v1.0 |
