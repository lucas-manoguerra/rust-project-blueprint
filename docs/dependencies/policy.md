# Política de dependencias

Antes de añadir un crate evalúa: necesidad, alternativas incluida std, mantenimiento, actividad, bus factor, MSRV, licencia, vulnerabilidades, dependencias transitivas, features, tamaño y coste de compilación. Activa solo features necesarias. Registra por qué el beneficio supera el coste y revisa dependencias abandonadas o sin uso.

## Automatización

`deny.toml` aplica controles sobre avisos de seguridad, licencias, versiones duplicadas y fuentes. La allowlist de licencias es deliberadamente explícita y actualmente admite MIT para el conjunto inicial. Si una dependencia legítima usa otra licencia, revisa el texto, compatibilidad y obligaciones antes de añadir su identificador SPDX; no amplíes la lista para silenciar un fallo sin evaluación.
