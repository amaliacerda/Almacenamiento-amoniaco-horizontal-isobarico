# Material generado con IA

Esta carpeta reúne y declara lo que se generó con inteligencia artificial en el proyecto y que no
es el texto del informe. La declaración completa de uso de IA (con la reflexión de la autora)
está al final del `README.md` de la raíz.

Herramienta: **Claude Opus 5.5 (Anthropic)**, usado a través de **Claude Code** (sesiones en la
nube y agentes), entre el 16-11-2026 y el 09-12-2026.

| Qué | Archivos | Para qué se usó la IA | Cómo se verificó |
|---|---|---|---|
| Código del modelo, scripts y tests | `src/horizontal/`, `scripts/`, `tests/` | Escribir, depurar y modificar el código | 84 tests (`pytest`), balances de masa y energía < 1e-5, caso base frente a CryoEvap original (< 0.2 %) |
| **Esquema físico (fig00)** | `scripts/esquema.py`, `figs/fig00_esquema_fisico.*` | Dibujar el esquema con los flujos de masa, energía y momentum y el volumen de control, con la nomenclatura de `docs/ecuaciones.md` | Revisión de que cada flujo y símbolo coincide con las ecuaciones y el código |
| Figuras y tablas de resultados | `scripts/barrido.py`, `scripts/caso_base.py`, `figs/` | Generar las figuras (ejes, unidades, CSV con los datos) y las tablas | Los CSV permiten revisar cada número; se regeneran con los scripts |
| **Referencia de ecuaciones** | `docs/ecuaciones.md` | Redactar la documentación técnica de las ecuaciones que resuelve el código | Contrastada con `src/horizontal/tanque_horizontal.py` y `geometria.py` |
| Documentación del código | comentarios y docstrings; sección "Ejecución y reproducibilidad" del `README.md`; `requirements.txt`, `environment.yml`, `pyproject.toml` | Documentar el código y las instrucciones de ejecución | Instalación y ejecución en un entorno limpio |
| Agentes de Claude Code | `AGENTS.md`, `CLAUDE.md`, `agentes/` | Instrucciones y registro de decisiones de los agentes (modelador, tester, graficador, revisor) | Decisiones de modelado aprobadas por la autora (registro en `AGENTS.md`) |
| Reporte de un agente (histórico) | `reporte_agente_graficador_2026-11-16.md` | Reporte automático del 16-11-2026 con el caso 3 provisional; no forma parte del informe | Reemplazado por los resultados vigentes en `figs/` |
