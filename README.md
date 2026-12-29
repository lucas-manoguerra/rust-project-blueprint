# Rust Project Blueprint

Plantilla adaptable para bibliotecas, CLI, servicios y workspaces Rust. Proporciona convenciones y automatización verificables sin imponer una arquitectura universal.

## Principios
- Requisitos y contratos antes que abstracciones.
- Módulos y crates cohesionados, con dependencias dirigidas.
- API pública mínima; encapsulamiento por defecto.
- Pruebas de contratos, errores, límites y regresiones.
- Dependencias justificadas por necesidad, mantenimiento, licencia y seguridad.
- Agentes auditables: nunca declarar una verificación no ejecutada.

## Inicio
1. Usa **Use this template**.
2. Completa [initial_prompt.md](initial_prompt.md).
3. Actualiza nombre, licencia y metadatos de Cargo.
4. Adapta o elimina el ejemplo de biblioteca.
5. Ejecuta:

    cargo fmt --all -- --check
    cargo clippy --workspace --all-targets --all-features -- -D warnings
    cargo test --workspace --all-features
    cargo test --workspace --doc
    cargo doc --workspace --no-deps

## Diseño
La estructura inicial es pequeña deliberadamente. Crea un workspace solo si los límites de compilación, distribución, reutilización o aislamiento de dependencias lo justifican. Consulta docs/architecture/principles.md y docs/testing/strategy.md.

## Agentes
Lee AGENTS.md antes de actuar y consulta las guías especializadas en skills/. Revisa cada diff y exige evidencia de las validaciones.

## Licencia
LICENSE contiene una propuesta MIT. Confirma que sea la licencia adecuada antes de distribuir.
