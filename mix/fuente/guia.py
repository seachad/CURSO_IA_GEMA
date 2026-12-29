"""python3 guia.py: convierte GUION.md y dia-a-dia/GUION.md en guia.html y dia-a-dia/guia.html (pip install markdown)"""
import re
from pathlib import Path
import markdown
R = Path(__file__).resolve().parents[2]
WEB = 'https://seachad.github.io/CURSO_IA_GEMA/'
CSS = '''main{padding-top:28px!important}main h1{font-size:clamp(34px,4.4vw,52px)}main h2{margin-top:1.5em}main p,main li{max-width:78ch}
.tabla{overflow-x:auto;margin:0 0 1.6em}table{border-collapse:collapse;width:100%;min-width:640px;font-size:17px;line-height:1.45}
th,td{text-align:left;vertical-align:top;padding:11px 14px 11px 0;border-bottom:1px solid var(--linea)}th{border-bottom:2px solid var(--tinta)}
.par{white-space:nowrap}.ppt{display:inline-block;margin:3px 2px;padding:5px 12px;border:2px solid var(--tinta);border-radius:6px;color:var(--tinta);font-weight:700;text-decoration:none}.ppt:hover{background:var(--tinta);color:#fff}
.lista{list-style:none;padding:0}.lista label{display:flex;gap:12px;align-items:flex-start;cursor:pointer}.lista input{width:20px;height:20px;margin:4px 0 0;flex:none}
@media print{nav{display:none}}'''


def slug(t, sep):  # las mismas anclas que pone GitHub
    return re.sub(r'[^\w\- ]', '', t.lower()).strip().replace(' ', '-')


def pagina(carpeta):
    raiz = '../' if carpeta else ''
    h = markdown.markdown((R / carpeta / 'GUION.md').read_text(encoding='utf-8'), extensions=['tables', 'toc', 'sane_lists'], extension_configs={'toc': {'slugify': slug}})
    h = h.replace('GUION.md', 'guia.html').replace(f'href="{WEB}', f'href="{raiz or "./"}')
    h = re.sub(r'<a href="(https://view\.officeapps[^"]*)">', r'<a class="ppt" target="_blank" rel="noopener" href="\1">', h)
    h = re.sub(r'<a href="([^"]*\.pptx)">', r'<a class="ppt" download href="\1">', h)
    h = re.sub(r'(<a class="ppt" target[^>]*>)abrir(</a>) o (<a class="ppt"[^>]*>)descargar(</a>)', r'<span class="par">\1Abrir\2\3Descargar\4</span>', h, flags=re.I)
    h = re.sub(r'<a href="([^"]*\.zip)">', r'<a download href="\1">', h)
    h = re.sub(r'<li>\[ \] (.*?)</li>', r'<li><label><input type="checkbox"><span>\1</span></label></li>', h, flags=re.S)
    h = h.replace('<ul>\n<li><label>', '<ul class="lista">\n<li><label>')
    h = h.replace('<table>', '<div class="tabla"><table>').replace('</table>', '</table></div>')
    tit = re.search(r'<h1[^>]*>(.*?)</h1>', h)[1]
    otra = '<a href="../guia.html">Guía de todos los cursos</a>' if carpeta else '<a href="dia-a-dia/guia.html">Guía de adultos y adolescentes</a>'
    css = 'dia.css' if carpeta else 'dia-a-dia/dia.css'
    html = f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{tit}</title><link rel="icon" href="{raiz}img/dron.svg">
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Bricolage+Grotesque:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{css}"><style>{CSS}</style></head><body>
<nav aria-label="Guías"><a href="{raiz}index_teacher.html">Entrada del profesor</a>{otra}<a href="{raiz}mix/ensayo.html">Ensayo: mix</a><a href="{raiz}dia-a-dia/ensayo-adultos.html">Ensayo: adultos</a><a href="{raiz}dia-a-dia/ensayo-adolescentes.html">Ensayo: adolescentes</a><a href="{raiz}ensayo-essentials.html">Ensayo: IA Essentials</a><a href="{raiz}kahoots.html">Kahoots</a></nav>
<main class="b">
{h}
</main></body></html>
'''
    (R / carpeta / 'guia.html').write_text(html, encoding='utf-8')


pagina(''); pagina('dia-a-dia')
if __name__ == '__main__': import version; version.sellar()
