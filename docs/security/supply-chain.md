# Seguridad de la cadena de suministro

## Inventario de componentes (SBOM)

El workflow de release genera un SBOM CycloneDX JSON junto al paquete fuente Cargo. La herramienta `cargo-cyclonedx` está fijada a la versión 0.5.10 y el documento usa CycloneDX 1.7. Se incluye en el artefacto de la ejecución y en `SHA256SUMS.txt`.

El SBOM describe el grafo de dependencias resuelto para la configuración de features usada por el generador. No equivale a una auditoría de seguridad, no garantiza que todas las dependencias sean necesarias y puede cambiar al resolver nuevas versiones si el proyecto no conserva un lockfile.

Para reproducibilidad de la resolución, las aplicaciones desplegables deberían versionar `Cargo.lock`. Las bibliotecas pueden optar por no versionarlo; en ese caso CI genera uno temporal para auditar el grafo de dependencias de esa ejecución. Registra qué configuración de features y target se usó al interpretar el SBOM.

## Auditoría de dependencias

El workflow Security genera `Cargo.lock` en el runner antes de ejecutar RustSec y cargo-deny. Esto permite auditar bibliotecas que no mantienen un lockfile en el repositorio. Revisa avisos, licencias, fuentes y versiones duplicadas; no ignores un hallazgo sin documentar la justificación y mitigación.

## Procedencia y attestations

Las attestations no se generan automáticamente en CI ni en el workflow normal de release. El workflow manual **Manual artifact attestations** reconstruye los artefactos desde un tag existente y genera dos attestations de GitHub:
- Procedencia SLSA del paquete fuente `.crate`.
- Attestation SBOM CycloneDX 1.7 asociada al mismo paquete.

Este flujo está separado de la validación/empaquetado habitual. No crea tags, GitHub Releases ni publica en crates.io. Los permisos elevados están limitados al job de attestations: `id-token: write`, `attestations: write` y `artifact-metadata: write`, junto con los permisos de lectura requeridos.

### Protección obligatoria del entorno

Antes de usar el flujo, configura el entorno `release-approval` en **Settings → Environments**:
1. Añade como único Required reviewer al mantenedor responsable (o los revisores reales que correspondan).
2. Deja desactivado **Prevent self-review** para que el único mantenedor pueda aprobar su propia ejecución manual.
3. Desactiva **Allow administrators to bypass configured protection rules** para impedir que el job continúe sin la aprobación configurada.
4. Guarda las reglas de protección.

GitHub permite que una sola persona de la lista de Required reviewers apruebe el job. La configuración de este entorno es una condición de seguridad: el workflow consulta la configuración antes de compilar y falla sin crear attestations si no encuentra un Required reviewer o si está activado Prevent self-review. No alcanza con que exista un entorno sin reglas de protección.

En repositorios públicos, los entornos y Required reviewers están disponibles en los planes actuales de GitHub Free, Pro y Team. Consulta la documentación de GitHub sobre [entornos y revisores requeridos](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments#required-reviewers).

### Ejecución y verificación

1. Ejecuta manualmente **Manual artifact attestations** desde Actions e indica un tag `vMAJOR.MINOR.PATCH` existente.
2. Aprueba el job mediante el entorno `release-approval`.
3. Descarga el artefacto `attested-source-crate-<tag>` y verifica `SHA256SUMS.txt` con `sha256sum -c SHA256SUMS.txt`.
4. Verifica la procedencia del paquete con `gh attestation verify <archivo.crate> --repo <owner/repo>`.
5. Revisa en GitHub las attestations asociadas al digest del artefacto. La attestation SBOM debe identificar el documento CycloneDX suministrado.

La attestation prueba la relación entre el artefacto y el workflow/identidad que lo generó; no demuestra que el software sea seguro ni que el SBOM sea exhaustivo.

## Integridad y reproducibilidad

Los checksums SHA-256 detectan corrupción o sustitución accidental si el checksum se obtiene por un canal confiable; por sí solos no prueban quién produjo el artefacto. Una attestation firmada aporta evidencia de procedencia, pero tampoco demuestra que el software sea seguro.

No declares un build reproducible solo porque dos ejecuciones compilen correctamente. Para afirmarlo, compara hashes de artefactos generados de forma independiente bajo condiciones documentadas (commit, toolchain, dependencias, target, variables de entorno y timestamps) y explica cualquier variación.

## Revisión humana

La plantilla asume un único mantenedor cuando el proyecto es individual. Para una decisión sensible basta la aprobación explícita de esa persona; no se exige una segunda aprobación ficticia. Si el proyecto incorpora más mantenedores, puede adaptar la política a su modelo real de gobierno. La aprobación no reemplaza las validaciones técnicas ni debe automatizarse mediante una aprobación simulada del agente.
