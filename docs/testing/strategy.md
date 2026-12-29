# Estrategia de pruebas

Deriva las pruebas de requisitos, invariantes y riesgos; no persigas cobertura sin significado.

- Unitarias: lógica local, límites y errores.
- Integración: contratos públicos y colaboración entre módulos.
- Propiedades: relaciones generales con entradas generadas.
- Regresión: cada bug corregido debe tener un test que lo reproduzca.
- Fuzzing: parsers y superficies expuestas a entradas no confiables.
- E2E: pocos flujos críticos, deterministas.
- Doc tests: ejemplos de API que compilan.

Evita red y servicios reales en unit tests. Usa dobles o entornos controlados para integraciones. Las pruebas deben ser deterministas y explicar un contrato observable.
