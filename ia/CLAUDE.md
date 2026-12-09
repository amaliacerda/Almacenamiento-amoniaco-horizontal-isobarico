# CLAUDE.md

> Archivo histórico (generado con IA). Se usó en la raíz del repositorio hasta el
> 2026-12-09; ahora está archivado en `ia/` y las rutas de abajo apuntan a su
> ubicación actual dentro del repositorio.

Claude Code carga este archivo al abrir el repositorio. La sesión principal
actúa como el orquestador del proyecto.

@ia/AGENTS.md
@docs/ecuaciones.md

## Rol de la sesión principal
Sigue las instrucciones de `orquestador.md` (archivado en `ia/agentes/orquestador.md`).
Los subagentes están en `ia/agentes/agents/`: modelador, tester-fisico, graficador
y revisor-numerico. Delega en ellos con la herramienta de agentes; no hagas su trabajo.

## Ubicación de los agentes en el repositorio
- `ia/AGENTS.md`: parámetros, reglas y registro de decisiones.
- `ia/agentes/agents/`: `modelador.md`, `tester_fisico.md`, `graficador.md` y `revisor_numerico.md`.
- `ia/agentes/orquestador.md`: la sesión principal (no es un subagente).
- `docs/ecuaciones.md`: referencia de ecuaciones.
Para volver a usarlos con Claude Code habría que copiar `CLAUDE.md` y `AGENTS.md` a la raíz,
y `ia/agentes/` a `.claude/` (con `agents/` dentro).
