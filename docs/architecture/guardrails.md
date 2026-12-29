# Guardas de arquitectura

## Qué garantiza Cargo
Cargo impide ciclos en el grafo de dependencias entre paquetes durante la resolución/build. No garantiza que el diseño interno de módulos sea cohesivo ni que las dependencias respeten límites de dominio.

## Reglas de revisión
- Mantén módulos privados por defecto.
- Evita que módulos de dominio dependan directamente de adaptadores concretos.
- Evita ciclos conceptuales aunque el grafo de crates sea acíclico.
- Separa crates solo cuando exista una frontera real de distribución, compilación, seguridad, reutilización o propiedad.
- No expongas tipos de implementación como parte de la API pública sin necesidad.
- Documenta los contratos entre crates y las reglas de dirección de dependencias.

## Cómo comprobar
1. Revisa el grafo con `cargo tree --workspace`.
2. Inspecciona la API con `cargo doc --workspace --no-deps`.
3. Ejecuta pruebas de integración contra las interfaces públicas.
4. Registra decisiones relevantes como ADR.

La plantilla no incorpora un linter de arquitectura basado en convenciones arbitrarias. Si el proyecto define reglas mecánicas adicionales (por ejemplo, capas o namespaces), añade un test específico que las compruebe y documente por qué son invariantes del proyecto.
