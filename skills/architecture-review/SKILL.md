# Skill: revisión de arquitectura

1. Resume requisitos, actores, límites e invariantes.
2. Inspecciona `cargo tree --workspace` y el grafo de crates.
3. Identifica ciclos conceptuales, acoplamiento, abstracciones prematuras y fugas de infraestructura.
4. Comprueba encapsulamiento y superficie pública con rustdoc y pruebas de integración.
5. Compara alternativas simples y registra decisiones duraderas como ADR.
6. Propón guardas automatizadas solo para reglas explícitas, estables y verificables.

Entrega hallazgos priorizados con ruta/evidencia, impacto, recomendación y coste. Cargo evita ciclos entre paquetes, pero no demuestra que la arquitectura interna sea correcta.
