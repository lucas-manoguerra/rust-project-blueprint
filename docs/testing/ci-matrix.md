# Matriz de CI

La matriz inicial prueba el proyecto en Linux, Windows y macOS usando Rust stable. La comprobación MSRV usa la versión declarada en `package.rust-version`.

Adapta la matriz al soporte real:
- No declares un target soportado si no puedes probarlo o mantenerlo.
- Añade targets cruzados cuando el producto los distribuya (por ejemplo WASM).
- Separa pruebas que requieren servicios externos o secretos.
- Mantén permisos mínimos en workflows.
- Evita duplicar validaciones costosas en cada sistema operativo si una única ejecución es suficiente.

La matriz de plantilla no implica que todos los proyectos deban soportar los tres sistemas.
