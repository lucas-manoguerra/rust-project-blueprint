# Instrucciones para agentes

## Antes de actuar
Lee README, Cargo.toml, este archivo y la documentación aplicable. Inspecciona el estado Git, el alcance y los contratos existentes. Si falta un requisito que cambia el diseño, pregunta en lugar de inventarlo.

## Ingeniería
- Privado por defecto; la API pública es un compromiso de compatibilidad.
- Prefiere biblioteca estándar; justifica cada dependencia por necesidad, alternativas, mantenimiento, licencia, MSRV y seguridad.
- Modela invariantes con tipos y errores explícitos.
- Evita unwrap/expect en producción salvo invariantes demostrables y documentadas.
- No introduzcas unsafe, macros, capas o crates sin necesidad demostrada.
- No ocultes errores ni edites lockfiles manualmente.
- No rompas contratos sin autorización y documentación de migración.
- Mantén workflows con permisos mínimos y revisa acciones de terceros.

## Flujo obligatorio
1. Resume plan, alcance y riesgos.
2. Implementa cambios incrementales.
3. Añade pruebas de éxito, error, límites y regresión.
4. Ejecuta formato, Clippy, tests y rustdoc aplicables.
5. Ejecuta `cargo deny check` si está instalado.
6. Revisa diff, API accidental, dependencias, secretos y documentación.
7. Informa comandos realmente ejecutados, resultados y limitaciones.

## Validación
    cargo fmt --all -- --check
    cargo clippy --workspace --all-targets --all-features -- -D warnings
    cargo test --workspace --all-features
    cargo test --workspace --doc
    cargo doc --workspace --no-deps
    cargo deny check

Nunca declares un comando aprobado si no observaste su resultado. Consulta skills/ para procedimientos especializados. Las skills no sustituyen aprobación humana para operaciones irreversibles. En un proyecto individual, basta la aprobación explícita de su único mantenedor; no inventes una segunda instancia de aprobación.
