# Modelo de amenazas inicial

Este documento es una guía para iniciar el análisis, no una certificación de seguridad.

## Activos
Identifica datos sensibles, credenciales, integridad de artefactos, disponibilidad y propiedad intelectual.

## Límites de confianza
Documenta entradas del usuario, archivos, red, procesos hijos, servicios externos, plugins y pipelines de CI.

## Preguntas mínimas
- ¿Qué entradas no son confiables y cómo se validan?
- ¿Dónde se almacenan secretos y cómo se evita registrarlos?
- ¿Qué permisos requiere cada proceso y workflow?
- ¿Cómo se manejan errores, paths, serialización y datos corruptos?
- ¿Qué dependencias transitivas forman parte de la superficie de ataque?
- ¿Cómo se actualizan y verifican artefactos?

## Registro de riesgos
| Activo / límite | Amenaza | Probabilidad | Impacto | Mitigación | Responsable |
|---|---|---|---|---|---|
| | | | | | |

Revisa el modelo cuando cambien integraciones, privilegios, formatos de entrada o distribución.
