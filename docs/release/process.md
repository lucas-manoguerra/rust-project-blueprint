# Proceso de release

## Objetivo y alcance

El workflow Release validation and packaging valida un tag y genera un paquete fuente Cargo como artefacto de GitHub Actions. También adjunta un SBOM CycloneDX JSON y checksums SHA-256. No publica en crates.io, no crea un GitHub Release y no modifica tags. Tiene permisos de solo lectura sobre el contenido.

## Preparación

1. Asegura que CI, seguridad y revisión de compatibilidad hayan terminado satisfactoriamente.
2. Revisa el diff desde el último release y clasifica los cambios según SemVer.
3. Actualiza CHANGELOG.md: mueve los cambios pertinentes desde [Unreleased] a una sección con el número de versión, por ejemplo `## [1.2.3] - YYYY-MM-DD`. Mantén una sección [Unreleased].
4. Actualiza la versión del paquete en Cargo.toml y los metadatos/migraciones que correspondan.
5. Comprueba que la versión no haya sido publicada previamente y que el tag propuesto no exista.
6. Obtén aprobación explícita del mantenedor. En un proyecto individual, la aprobación de su único mantenedor es suficiente.

## Validación y artefactos

El workflow se ejecuta al enviar un tag `vMAJOR.MINOR.PATCH` (también admite prerelease/build metadata SemVer) o manualmente indicando un tag existente. El script `scripts/check-release.py` comprueba:
- Sintaxis SemVer del tag.
- Coincidencia exacta entre tag y versión del paquete raíz Cargo.
- Existencia de una sección de changelog para esa versión y conservación de [Unreleased].

Luego ejecuta formato, Clippy, tests, doctests, generación de rustdoc, inspección del contenido y `cargo package`. Instala `cargo-cyclonedx` en una versión fijada y genera un SBOM CycloneDX 1.7 JSON. Sube el archivo `.crate`, el SBOM y sus checksums SHA-256 como artefactos con retención de 30 días.

El artefacto principal es un paquete fuente Cargo, no un binario ejecutable. El SBOM describe el grafo de dependencias resuelto para la configuración utilizada por el generador; consulta [seguridad de la cadena de suministro](../security/supply-chain.md). Descarga los artefactos desde la ejecución del workflow y verifica los checksums antes de distribuirlos.

## Attestations manuales

El workflow separado **Manual artifact attestations** se ejecuta únicamente mediante `workflow_dispatch` y recibe un tag existente. Vuelve a validar y construir el paquete, genera el SBOM y los checksums, y crea attestations firmadas de procedencia SLSA y SBOM. Antes de continuar, requiere que el entorno protegido `release-approval` esté configurado con al menos un Required reviewer y con **Prevent self-review** desactivado; el job requiere una aprobación del entorno. En un proyecto individual, configura al único mantenedor como Required reviewer.

Este flujo no crea tags ni GitHub Releases, no publica en crates.io y no modifica el workflow normal de release. Consulta [seguridad de la cadena de suministro](../security/supply-chain.md) para la configuración del entorno y la verificación de attestations.

## Binarios multiplataforma

Solo añade una matriz de binarios cuando el producto contenga targets ejecutables y haya declarado plataformas soportadas. Define para cada artefacto:
- Target triple y toolchain.
- Sistema operativo y arquitectura.
- Requisitos de linker, SDK y bibliotecas del sistema.
- Pruebas nativas o evidencia de ejecución en emulador/runner adecuado.
- Nombre/versionado del artefacto, licencia, avisos y checksum.

La compilación cruzada confirma que se pudo compilar para un target; no demuestra que el binario funcione allí. No generes binarios para plataformas no soportadas solo para ampliar la matriz.

## Publicación

Después de revisar y aprobar los artefactos:
1. Crea el GitHub Release asociado al tag, si corresponde.
2. Adjunta los artefactos y checksums verificados.
3. Publica en crates.io únicamente si el proyecto es publicable y el mantenedor lo autorizó.
4. Verifica la disponibilidad, metadatos y documentación pública.
5. Registra commit, versión, artefactos, checksums y enlaces de publicación.

Los tokens de publicación deben almacenarse como secretos protegidos en el entorno de release, nunca en archivos del repositorio. No habilites publicación automática por defecto.

## Rollback y correcciones

No sobrescribas una versión publicada. Para corregir un release, prepara una nueva versión siguiendo SemVer y documenta el impacto. Si un artefacto se retira, conserva el registro del incidente y comunica instrucciones de actualización.
