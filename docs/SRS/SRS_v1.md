# Especificación de Requisitos de Software (SRS) — v1.0

**Proyecto:** Sistema de Turnos
**Versión del documento:** 1.0
**Estado:** Aprobado (línea base v1.0)

## 1. Propósito

Definir los requisitos funcionales y no funcionales del Sistema de Turnos, una aplicación
mínima que permite generar y gestionar turnos de atención al cliente.

## 2. Alcance

El sistema permite registrar clientes en una cola, generar un identificador de turno,
consultar el turno actual y avanzar la cola. No incluye persistencia en base de datos ni
interfaz gráfica en esta versión.

## 3. Requisitos Funcionales

| ID | Descripción |
|----|-------------|
| REQ-001 | El sistema debe permitir generar un nuevo turno con un identificador único incremental (ej. T-001, T-002). |
| REQ-002 | El sistema debe permitir consultar el turno actualmente en atención. |
| REQ-003 | El sistema debe permitir avanzar la cola al siguiente turno disponible. |
| REQ-004 | El sistema debe permitir consultar la cantidad de turnos pendientes en la cola. |
| REQ-007 | El sistema debe permitir cancelar un turno generado antes de que sea atendido. *(Agregado después de la baseline v1.0, ver CHANGELOG)* |

## 4. Requisitos No Funcionales

| ID | Descripción |
|----|-------------|
| RNF-001 | El sistema debe ejecutarse en menos de 1 segundo para operaciones de generación/consulta de turno (rendimiento). |
| RNF-002 | El código fuente debe estar versionado en Git y ser reproducible a partir de cualquier tag publicado (trazabilidad/configuración). |

## 5. Historial de versiones del documento

| Versión | Fecha | Cambio |
|---------|-------|--------|
| 1.0 | 2026-07-27 | Versión inicial, aprobada como parte de la línea base v1.0 |
| 1.1 (pendiente) | 2026-07-27 | Se agrega REQ-007 (cancelación de turno) como cambio posterior a la baseline v1.0 |
