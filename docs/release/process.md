# Proceso de release

## Objetivo y alcance

El workflow Release validation and packaging valida un tag y genera un paquete fuente Cargo como artefacto de GitHub Actions. No publica en crates.io, no crea un GitHub Release y no modifica tags. Tiene permisos de solo lectura sobre el contenido.

## Preparación

1. Asegura que CI, seguridad y revisión de compatibilidad hayan terminado satisfactoriamente.
2. Revisa el diff desde el último release y clasifica los cambios según SemVer.
3. Actualiza CHANGELOG.md: mueve los cambios pertinentes desde [Unreleased] a una sección con el número de versión, por ejemplo `## [1.2.3] - YYYY-MM-DD`. Mantén una sección [Unreleased].
4. Actualiza la versión del paquete en Cargo.toml y los metadatos/migraciones que correspondan.
5. Comprueba que la versión no haya sido publicada previamente y que el tag propuesto no exista.
6. Solicita revisión y aprobación del mantenedor.

## Validación y artefactos

El workflow se ejecuta al enviar un tag `vMAJOR.MINOR.PATCH` (también admite prerelease/build metadata SemVer) o manualmente indicando un tag existente. El script `scripts/check-release.py` comprueba:
- Sintaxis SemVer del tag.
- Coincidencia exacta entre tag y versión del paquete raíz Cargo.
- Existencia de una sección de changelog para esa versión y conservación de [Unreleased].

Luego ejecuta formato, Clippy, tests, doctests, generación de rustdoc, inspección del contenido y `cargo package`. Sube el archivo `.crate` y su checksum SHA-256 como artefacto con retención de 30 días.

El artefacto es un paquete fuente Cargo, no un binario ejecutable. Descárgalo desde la ejecución del workflow y verifica el checksum antes de distribuirlo.

## Binarios multiplataforma

Solo añade una matriz de binarios cuando el producto contenga targets ejecutables y haya declarado plataformas soportadas. Define para cada artefacto:
- Target triple y toolchain.
- Sistema operativo y arquitectura.
- Requisitos de linker, SDK y bibliotecas del sistema.
- Pruebas nativas o evidencia de ejecución en emulador/runner adecuado.
- Nombre/versionado del artefacto, licencia, avisos y checksum.

La compilación cruzada confirma que se pudo compilar para un target; no demuestra que el binario funcione allí. No generes binarios para plataformas no soportadas solo para ampliar la matriz.

## Publicación manual

Después de revisar los artefactos y aprobarlos:
1. Crea el GitHub Release asociado al tag, si corresponde.
2. Adjunta los artefactos y checksums verificados.
3. Publica en crates.io únicamente si el proyecto es publicable y el mantenedor lo autorizó.
4. Verifica la disponibilidad, metadatos y documentación pública.
5. Registra commit, versión, artefactos, checksums y enlaces de publicación.

Los tokens de publicación deben almacenarse como secretos protegidos en el entorno de release, nunca en archivos del repositorio. No habilites publicación automática por defecto.

## Rollback y correcciones

No sobrescribas una versión publicada. Para corregir un release, prepara una nueva versión siguiendo SemVer y documenta el impacto. Si un artefacto se retira, conserva el registro del incidente y comunica instrucciones de actualización.
