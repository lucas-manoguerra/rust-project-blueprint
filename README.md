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
5. Revisa [la política de dependencias](docs/dependencies/policy.md), [el modelo de amenazas](docs/security/threat-model.md) y [las guardas de arquitectura](docs/architecture/guardrails.md).
6. Ejecuta:

    cargo fmt --all -- --check
    cargo clippy --workspace --all-targets --all-features -- -D warnings
    cargo test --workspace --all-features
    cargo test --workspace --doc
    cargo doc --workspace --no-deps
    cargo deny check

## CI
La matriz inicial ejecuta calidad en Linux, Windows y macOS, además de comprobar la MSRV declarada. Los workflows de seguridad ejecutan RustSec y cargo-deny; CodeQL analiza el código. El workflow PR quality repite los controles principales en cada pull request. Adapta targets y sistemas operativos al soporte real del producto: una matriz verde no sustituye pruebas sobre plataformas no declaradas como soportadas.

## Compatibilidad de API
El workflow API compatibility es opt-in: añade la etiqueta check-api-compatibility a un PR para comparar la API con la rama base, o ejecútalo manualmente. Requiere una biblioteca con API pública y un baseline válido; para binarios o proyectos sin baseline, el resultado debe interpretarse como no aplicable/bloqueado, no como compatible. La comprobación automática no sustituye la revisión semver.

## Auditoría local
- Linux/macOS: bash scripts/audit.sh
- Windows PowerShell: ./scripts/audit.ps1

Los informes se guardan en reports/; consulta [cómo interpretarlos](docs/operations/audit-reports.md). Los controles que no se ejecuten se marcan explícitamente como SKIP.

## Releases, SBOM y distribución
El workflow de release valida el tag SemVer contra Cargo.toml y CHANGELOG.md, ejecuta las comprobaciones y genera un paquete fuente Cargo, un SBOM CycloneDX JSON y checksums SHA-256. No publica automáticamente ni crea releases. El workflow manual **Manual artifact attestations** reconstruye un tag existente y genera procedencia SLSA y attestation SBOM, protegido por el entorno `release-approval` y una aprobación del único mantenedor. No crea tags ni releases ni publica en crates.io. Consulta el [proceso de release](docs/release/process.md) y la [política de cadena de suministro](docs/security/supply-chain.md).

## Diseño y decisiones
La estructura inicial es pequeña deliberadamente. Crea un workspace solo si los límites de compilación, distribución, reutilización o aislamiento de dependencias lo justifican. Cargo impide ciclos entre crates, pero no garantiza cohesión de módulos ni límites de dominio; consulta [guardas de arquitectura](docs/architecture/guardrails.md). Registra decisiones duraderas con la [plantilla ADR](docs/architecture/adr-template.md).

## Agentes y gobernanza
Lee AGENTS.md antes de actuar y consulta las guías especializadas en skills/. Las skills agent-workflow, pull-request-review y compatibility-review definen entradas, precondiciones, procedimiento, resultados, criterios de aceptación y límites de seguridad. En un proyecto individual, la aprobación explícita de su único mantenedor es suficiente; no se exige una segunda aprobación. Consulta [gobernanza](docs/operations/governance.md).

## Licencia
LICENSE contiene una propuesta MIT. Confirma que sea la licencia adecuada antes de distribuir.
