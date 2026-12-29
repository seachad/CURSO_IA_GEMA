# Cursos de IA

Portada con todos los cursos: https://seachad.github.io/CURSO_IA_GEMA/ (`index.html`)

**Entrada del profesor:** `index_teacher.html`. Ninguna página de alumnos puede enlazar a ella ni a guías, hojas de ensayo, presentaciones o kahoots; `version.py` se detiene si encuentra un enlace.

**Guía para dar los cursos:** [como página web](https://seachad.github.io/CURSO_IA_GEMA/guia.html), con las presentaciones para abrir o descargar. Su texto está en [GUION.md](GUION.md) y [dia-a-dia/GUION.md](dia-a-dia/GUION.md); después de cambiarlo, ejecuta `python3 mix/fuente/guia.py`.

## IA Essentials

Curso práctico para empezar con la IA usando ChatGPT gratuito.

1. **Sesión 1, una hora:** cada alumno hace un juego de líneas en 3D y una página web para presentarlo.
2. **Sesión 2, 45 minutos:** reparte el trabajo entre cuatro IAs: planner, planner_critic, programmer y tester. Todas comparten una memoria, `proyecto.md`.

- **Web del curso:** `essentials.html` (sesión 1) y `equipo.html` (sesión 2)
- **Presentación:** [abrir](https://view.officeapps.live.com/op/view.aspx?src=https%3A%2F%2Fseachad.github.io%2FCURSO_IA_GEMA%2Fmaterial%2Fia-essentials.pptx) o [descargar](https://seachad.github.io/CURSO_IA_GEMA/material/ia-essentials.pptx), con lo que hay que decir en las notas de cada diapositiva
- **Guion para quien da la clase:** [GUION.md](GUION.md)
- **Equipo para Codex:** [material/equipo-codex.zip](material/equipo-codex.zip), con sus archivos en `material/equipo-codex/`
- **Ejemplos:** [juego](ejemplos/juego.html), [web](ejemplos/web.html), [relevo entre chats](ejemplos/relevo.md) y [memoria compartida](ejemplos/proyecto.md)

## IA para el día a día

Cursos para adultos y para adolescentes, con dos sesiones cada uno, en `dia-a-dia/`. Guion: [dia-a-dia/GUION.md](dia-a-dia/GUION.md)

## IA mix: adultos y adolescentes juntos

Taller de 1 hora y 54 minutos por videollamada, para adultos y adolescentes juntos, sin equipos, en la carpeta `mix/`.

- **Web:** [mix/index.html](mix/index.html)
- **Hoja de ensayo para quien da la clase, con soluciones:** [mix/ensayo.html](mix/ensayo.html)
- **Kahoots de todos los cursos:** [página con archivos y respuestas](https://seachad.github.io/CURSO_IA_GEMA/kahoots.html). Los archivos están en `mix/kahoot/` y salen de `mix/fuente/kahoot.py`
- **Presentación:** [abrir](https://view.officeapps.live.com/op/view.aspx?src=https%3A%2F%2Fseachad.github.io%2FCURSO_IA_GEMA%2Fmix%2Fia-mix.pptx) o [descargar](https://seachad.github.io/CURSO_IA_GEMA/mix/ia-mix.pptx)
- **Datos inventados:** `mix/datos/`
- **Para cambiar algo:** edita `mix/fuente/textos.py` o `ensayo.py` y ejecuta `python3 kahoot.py`, `python3 build.py`, `python3 ppt.py` y `python3 dia2.py` (segundas sesiones de `dia-a-dia/`) en `mix/fuente/`. Las hojas de ensayo de los demás cursos salen de `python3 hojas.py`. Tras cambiar un `GUION.md`, `python3 guia.py`. Todos actualizan solos las versiones; si editas a mano un `.html` o un `.pptx`, ejecuta `python3 version.py`. Los kahoots necesitan `openpyxl`; la PPT, `python-pptx` y `qrcode`; y la carpeta de prueba, `python-docx`, `reportlab` y `Pillow`.

## Publicarlo en GitHub Pages

1. En el repositorio, entra en **Settings** y luego en **Pages**.
2. En **Source**, elige **Deploy from a branch**.
3. Elige la rama **main** y la carpeta **/ (root)**, y pulsa **Save**.
4. Espera unos minutos y abre https://seachad.github.io/CURSO_IA_GEMA/
