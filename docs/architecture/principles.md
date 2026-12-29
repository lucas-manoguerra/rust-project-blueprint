# Principios de arquitectura

La arquitectura responde a requisitos demostrables. No adoptes DDD, hexagonal, microservicios o Clean Architecture por moda.

## Modularidad
- Cada módulo/crate tiene una responsabilidad cohesiva y límites explícitos.
- Evita ciclos, dependencias bidireccionales y módulos dios.
- Mantén infraestructura fuera del dominio cuando exista un dominio real.
- Crea crates separados solo por razones de compilación, distribución, reutilización, aislamiento o propiedad.

## Encapsulamiento
- Privado por defecto; cada elemento público amplía el contrato.
- Modela estados válidos con tipos, enums y constructores.
- Documenta precondiciones, errores, efectos, concurrencia y seguridad.
- Distingue errores recuperables de fallos de programación.

## Decisiones
Registra decisiones duraderas como ADR con contexto, alternativas, decisión, consecuencias y estado. Revisa cuando cambien requisitos o restricciones.
