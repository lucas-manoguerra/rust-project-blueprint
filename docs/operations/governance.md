# Gobernanza para proyectos individuales

## Responsable

En un proyecto mantenido por una sola persona, el mantenedor es la autoridad de aprobación. No se exige una segunda persona ni una revisión de pares artificial para completar un flujo.

## Acciones que requieren aprobación explícita

El agente puede preparar cambios y ejecutar validaciones no destructivas dentro del alcance autorizado. Debe detenerse y pedir aprobación al mantenedor antes de:

- Publicar paquetes en crates.io u otro registry.
- Crear o mover tags y GitHub Releases.
- Habilitar permisos de escritura, secrets o attestations en workflows.
- Firmar artefactos usando credenciales o identidades del proyecto.
- Eliminar recursos, reescribir historia compartida o ejecutar operaciones irreversibles.
- Cambiar la política de protección de ramas o el modelo de acceso.

Una aprobación explícita del único mantenedor es suficiente. No se requiere aprobación adicional.

## Evidencia mínima

Antes de solicitar aprobación, presentar el diff, los artefactos y sus checksums, resultados observados de CI, riesgos conocidos y la acción concreta que se ejecutará. Si una validación sigue pendiente o falló, indicarlo sin presentarla como aprobada.

La aprobación debe referirse a la acción y al artefacto concretos. No reutilizar una aprobación antigua para un artefacto distinto o un cambio material.
