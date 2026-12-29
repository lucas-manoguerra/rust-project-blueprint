# Gestión de releases

## Input
- Versión objetivo y tag propuesto.
- CHANGELOG, Cargo.toml, Cargo.lock si corresponde, CI y política de distribución.
- Tipo de producto: biblioteca, binario, servicio o workspace.

## Precondiciones
- Confirmar que el mantenedor autorizó preparar el release. En un proyecto individual, la aprobación explícita de su único mantenedor es suficiente; no exigir una segunda aprobación.
- Identificar el paquete publicable y su versión.
- Confirmar que el tag apunta al commit revisado.
- Verificar que existe una sección de changelog para la versión.
- No asumir que un crate de biblioteca requiere binarios multiplataforma.

## Procedimiento
1. Clasificar cambios desde el último release y determinar el incremento SemVer.
2. Revisar API pública, compatibilidad, migraciones y notas de actualización.
3. Confirmar que Cargo.toml, tag y sección de CHANGELOG coinciden.
4. Ejecutar formato, Clippy, tests, doctests y documentación.
5. Inspeccionar el contenido de distribución con cargo package --list.
6. Ejecutar cargo package y comprobar que el paquete se verifica correctamente.
7. Para binarios, definir explícitamente SO, arquitectura, target triple, linker y soporte real; compilar y probar cada target declarado.
8. Generar checksums SHA-256 y registrar toolchain, commit y targets.
9. Revisar licencias, avisos, archivos incluidos, secretos y datos de configuración.
10. Preparar instrucciones de instalación, actualización y rollback.
11. Solicitar aprobación explícita antes de crear tags, publicar en un registry o adjuntar assets a un release.

## Salida
- Paquete, versión, tag y commit.
- Resultados de validación y herramientas usadas.
- Artefactos generados, targets y checksums.
- Compatibilidad/migraciones conocidas.
- Pasos manuales pendientes y aprobaciones requeridas.

## Criterios de aceptación
- Tag, versión de Cargo y changelog coinciden.
- Tests y validaciones requeridas pasan.
- El paquete se construye y verifica.
- Artefactos y checksums corresponden al mismo build.
- Los targets distribuidos están declarados y probados.
- Los pasos no ejecutados quedan identificados explícitamente.

## Límites de seguridad
- No publicar, crear tags, crear releases ni modificar permisos sin autorización explícita.
- No guardar tokens de registry en el repositorio ni exponerlos en logs.
- No añadir secretos a artefactos.
- No presentar una compilación cruzada como prueba de ejecución en el target.
- No llamar reproducible a un build sin evidencia de reproducibilidad bit a bit.
