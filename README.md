# Ayudémonos · videos y piezas

Respaldo privado del trabajo con Claude.

- `CLAUDE.md` — reglas de trabajo (estilo de videos, autorización de créditos). Se carga solo al abrir el repo.
- `videos/` — proyectos de cada video (escena.html, voz, timeline) + `LINEA-ESTILO.md`.
  Plantilla vigente: `videos/2026-12-03 · El celular es una droga/escena.html`.
- `piezas/` — piezas gráficas (Día del Médico, logo corregido `logo-c.png`).
- `entregas/` — videos finales en 1080p.
- `config/` — copia de las instrucciones globales y del kit de render `videos-explicativos-claude`.

## En una sesión nueva
Decirle a Claude: «recupera mi repositorio ayudemonos-videos».
Claude debe reinstalar el kit: `cp -r config/videos-explicativos-claude ~/.claude/skills/`
y copiar `CLAUDE.md` a `~/.claude/CLAUDE.md`. Las rutas de la plantilla en CLAUDE.md apuntan a
/root/Documentos/Videos explicativos — si no existe, copiar `videos/` ahí.
