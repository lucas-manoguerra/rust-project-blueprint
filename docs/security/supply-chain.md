# Seguridad de la cadena de suministro

## Inventario de componentes (SBOM)

El workflow de release genera un SBOM CycloneDX JSON junto al paquete fuente Cargo. La herramienta `cargo-cyclonedx` está fijada a la versión 0.5.10 y el documento usa CycloneDX 1.7. Se incluye en el artefacto de la ejecución y en `SHA256SUMS.txt`.

El SBOM describe el grafo de dependencias resuelto para la configuración de features usada por el generador. No equivale a una auditoría de seguridad, no garantiza que todas las dependencias sean necesarias y puede cambiar al resolver nuevas versiones si el proyecto no conserva un lockfile.

Para reproducibilidad de la resolución, las aplicaciones desplegables deberían versionar `Cargo.lock`. Las bibliotecas pueden optar por no versionarlo; en ese caso CI genera uno temporal para auditar el grafo de dependencias de esa ejecución. Registra qué configuración de features y target se usó al interpretar el SBOM.

## Auditoría de dependencias

El workflow Security genera `Cargo.lock` en el runner antes de ejecutar RustSec y cargo-deny. Esto permite auditar bibliotecas que no mantienen un lockfile en el repositorio. Revisa avisos, licencias, fuentes y versiones duplicadas; no ignores un hallazgo sin documentar la justificación y mitigación.

## Procedencia y attestations

La plantilla no habilita attestations automáticamente. Para firmar procedencia de un artefacto en GitHub Actions, el workflow que lo genera debe conceder explícitamente `id-token: write` y `attestations: write` (además de `contents: read`) y ejecutar `actions/attest@v4` después de crear el artefacto. GitHub documenta también `artifact-metadata: write` para el almacenamiento de metadatos en la configuración actual.

Ejemplo opcional para un workflow dedicado, tras decidir qué artefacto se atestará:

```yaml
permissions:
  contents: read
  id-token: write
  attestations: write
  artifact-metadata: write

steps:
  - name: Generate build provenance
    uses: actions/attest@v4
    with:
      subject-path: path/to/release-artifact
```

No copies este bloque a workflows de CI generales. Añadir estos permisos cambia la capacidad del workflow y requiere una decisión explícita del mantenedor. Para verificar un artefacto descargado, usa `gh attestation verify <archivo> --repo <owner/repo>` con una versión de GitHub CLI que soporte attestations.

## Integridad y reproducibilidad

Los checksums SHA-256 detectan corrupción o sustitución accidental si el checksum se obtiene por un canal confiable; por sí solos no prueban quién produjo el artefacto. Una attestation firmada aporta evidencia de procedencia, pero tampoco demuestra que el software sea seguro.

No declares un build reproducible solo porque dos ejecuciones compilen correctamente. Para afirmarlo, compara hashes de artefactos generados de forma independiente bajo condiciones documentadas (commit, toolchain, dependencias, target, variables de entorno y timestamps) y explica cualquier variación.

## Revisión humana

La plantilla asume un único mantenedor cuando el proyecto es individual. Para una decisión sensible basta la aprobación explícita de esa persona; no se exige una segunda aprobación ficticia. Si el proyecto incorpora más mantenedores, puede adaptar la política a su modelo real de gobierno. La aprobación no reemplaza las validaciones técnicas ni debe automatizarse mediante una aprobación simulada del agente.
