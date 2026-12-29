"""python3 version.py: pone la versión en cada página y presentación, y actualiza versiones.json y versiones.html.
Se ejecuta solo al acabar build.py, ppt.py, dia2.py, hojas.py y guia.py. Si editas a mano un .html o un .pptx, ejecútalo tú.
La versión sube 1 cuando el contenido cambia respecto a lo publicado (origin/main)."""
import base64, hashlib, io, json, re, subprocess, zipfile
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
R = Path(__file__).resolve().parents[2]
WEB = 'https://seachad.github.io/CURSO_IA_GEMA/'
COSAS = [
 ('IA mix', [('mix/ia-mix.pptx', 'Presentación'), ('mix/ensayo.html', 'Hoja de ensayo'), ('mix/index.html', 'Página de los alumnos')]),
 ('Para quien da la clase', [('dia-a-dia/ensayo-adultos.html', 'Hoja de ensayo de adultos'), ('dia-a-dia/ensayo-adolescentes.html', 'Hoja de ensayo de adolescentes'), ('ensayo-essentials.html', 'Hoja de ensayo de IA Essentials'), ('guia.html', 'Guía de todos los cursos'), ('dia-a-dia/guia.html', 'Guía de adultos y adolescentes'), ('kahoots.html', 'Los kahoots')]),
 ('Adultos', [('dia-a-dia/ia-dia-a-dia-adultos.pptx', 'Presentación, sesión 1'), ('dia-a-dia/adultos.html', 'Página, sesión 1'), ('dia-a-dia/ia-dia-a-dia-adultos-2.pptx', 'Presentación, sesión 2'), ('dia-a-dia/adultos-2.html', 'Página, sesión 2')]),
 ('Adolescentes', [('dia-a-dia/ia-dia-a-dia-adolescentes.pptx', 'Presentación, sesión 1'), ('dia-a-dia/adolescentes.html', 'Página, sesión 1'), ('dia-a-dia/ia-dia-a-dia-adolescentes-2.pptx', 'Presentación, sesión 2'), ('dia-a-dia/adolescentes-2.html', 'Página, sesión 2')]),
 ('IA Essentials', [('material/ia-essentials.pptx', 'Presentación'), ('essentials.html', 'Página, sesión 1'), ('equipo.html', 'Página, sesión 2')]),
 ('Para enviar al acabar', [('apuntes-mix.html', 'Apuntes del mix'), ('apuntes-adultos.html', 'Apuntes de adultos'), ('apuntes-adolescentes.html', 'Apuntes de adolescentes'), ('apuntes-essentials.html', 'Apuntes de IA Essentials')]),
 ('Entradas', [('index_teacher.html', 'Entrada del profesor'), ('index.html', 'Todos los cursos'), ('dia-a-dia/index.html', 'Entrada de adultos y adolescentes')])]
SELLO = re.compile(r'\n?<!-- version -->.*?<!-- /version -->', re.S)
# Páginas de alumnos: no pueden enlazar a nada del profesor. Las demás llevan noindex y un enlace a su entrada.
ALUMNOS = {'mix/index.html', 'index.html', 'dia-a-dia/index.html', 'dia-a-dia/adultos.html', 'dia-a-dia/adultos-2.html', 'dia-a-dia/adolescentes.html', 'dia-a-dia/adolescentes-2.html', 'essentials.html', 'equipo.html'}
PROHIBIDO = re.compile(r'href="[^"]*(?:index_teacher|apuntes-|guia\.html|GUION|ensayo|kahoots\.html|versiones\.html|\.pptx|/kahoot/|github\.com/seachad)[^"]*"', re.I)
NOINDEX = '<meta name="robots" content="noindex,nofollow">'
FIRMA = 'version-del-curso'
txt = lambda x: f'Versión {x["v"]} · {x["fecha"]}'

JS = '''(function(){var c=document.getElementById('ver'),e=c.querySelector('span'),a=document.getElementById('ver-aviso'),mia=+c.dataset.v;
function mira(){fetch(c.dataset.raiz+'versiones.json?t='+Date.now(),{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){
document.querySelectorAll('[data-ver]').forEach(function(x){var y=j[x.dataset.ver];if(y)x.textContent='versión '+y.v+' · '+y.fecha});
var u=j[c.dataset.f];if(!u)return;var vieja=u.v>mia;e.textContent=vieja?'Hay una más nueva':'Es la última';c.style.background=vieja?'#c2341d':'#1c2340';a.hidden=!vieja;
if(vieja){a.querySelector('b').textContent='Esta página es antigua: tienes la versión '+mia+' y ya está la '+u.v+'.';a.querySelector('button').onclick=function(){location.replace(location.pathname+'?v='+u.v+location.hash)}}
}).catch(function(){e.textContent='No se ha podido comprobar'})}
mira();setInterval(mira,60000);document.addEventListener('visibilitychange',function(){if(!document.hidden)mira()})})();'''

def sello_html(f, x):
    raiz = '../' * f.count('/')
    enl = '' if f in ALUMNOS or f.startswith('apuntes-') else ''.join(f' · <a href="{raiz}{u}" style="color:#ffd166">{t}</a>' for u, t in (('index_teacher.html', 'Entrada del profesor'), ('versiones.html', 'Ver todas las versiones')) if u != f)
    return f'''
<!-- version --><div id="ver" data-v="{x['v']}" data-f="{f}" data-raiz="{raiz}" style="background:#1c2340;color:#fff;font:700 15px/1.4 Verdana,sans-serif;padding:7px 16px;text-align:center">{txt(x)} · <span>Comprobando…</span>{enl}</div>
<div id="ver-aviso" role="status" hidden style="position:fixed;left:12px;right:12px;bottom:12px;z-index:99;max-width:640px;margin:auto;background:#ffd166;color:#1c2340;border:3px solid #c2341d;border-radius:8px;padding:14px 18px;font:16px/1.4 Verdana,sans-serif"><b></b> <button type="button" style="min-height:44px;margin-top:8px;padding:8px 18px;border:0;border-radius:6px;background:#1c2340;color:#fff;font:700 16px Verdana,sans-serif;cursor:pointer">Abrir la última</button></div>
<script>{JS}</script><!-- /version -->'''

def pestanas(t):  # los enlaces a otra página se abren en otra pestaña; las anclas (#) y las descargas, no
    def a(m):
        x = m[0]; u = re.search(r'\shref="([^"]*)"', x)
        if not u or u[1].startswith(('#', 'data:', 'mailto:')) or re.search(r'\sdownload\b', x.replace(u[0], '')) or ' target=' in x: return x
        return x[:-1] + ' target="_blank"' + ('' if ' rel=' in x else ' rel="noopener"') + '>'
    return re.sub(r'<a\s[^>]*>', a, t)
def limpio_html(t): return SELLO.sub('', t).replace(NOINDEX, '')
def huella_html(t):  # del .zip incrustado cuentan los archivos, no sus fechas (cambian en cada generación)
    def zip_(m):
        z = zipfile.ZipFile(io.BytesIO(base64.b64decode(m[1])))
        return ''.join(sorted(n + hashlib.sha256(contenido(n, z.read(n))).hexdigest() for n in z.namelist()))
    return hashlib.sha256(re.sub(r'data:application/zip;base64,([\w+/=]+)', zip_, limpio_html(t)).encode()).hexdigest()[:16]
def contenido(n, d):  # .docx, .xlsx y .pdf también llevan fechas dentro
    if n.endswith(('.docx', '.xlsx')):
        z = zipfile.ZipFile(io.BytesIO(d)); return b''.join(z.read(x) for x in sorted(z.namelist()) if not x.startswith('docProps/'))
    if n.endswith('.pdf'): return re.sub(rb'/(CreationDate|ModDate) \([^)]*\)|/ID\s*\[.*?\]|% ReportLab.*', b'', d)
    return d

def abre_ppt(f):
    from pptx import Presentation
    from lxml import etree
    p = Presentation(R / f); m = hashlib.sha256(); antes = set()
    for s in p.slides:
        for sh in [x for x in s.shapes if x.name == FIRMA]: antes.add(sh.text_frame.text); sh._element.getparent().remove(sh._element)
        m.update(etree.tostring(s._element, method='c14n'))
        if s.has_notes_slide: m.update(s.notes_slide.notes_text_frame.text.encode())

        for r in s.part.rels.values():
            if 'image' in r.reltype: m.update(hashlib.sha256(r.target_part.blob).digest())
            elif r.is_external: m.update((r.rId + r.target_ref).encode())
    return p, m.hexdigest()[:16], antes

def sella_ppt(f, p, x):
    from pptx.util import Inches as I, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN
    for i, s in enumerate(p.slides):
        b = s.shapes.add_textbox(I(8.6), I(7.06), I(4.6), I(.36)); b.name = FIRMA; q = b.text_frame.paragraphs[0]; q.alignment = PP_ALIGN.RIGHT
        r = q.add_run(); r.text = txt(x); r.font.size = Pt(16 if not i else 12); r.font.bold = not i; r.font.color.rgb = RGBColor.from_string('7C829B' if i else 'FFFFFF')  # la primera diapositiva siempre es oscura
    p.save(R / f)

def sellar():
    base = {}
    g = subprocess.run(['git', 'show', 'origin/main:versiones.json'], cwd=R, capture_output=True, text=True)
    if g.returncode == 0: base = json.loads(g.stdout)
    elif (R / 'versiones.json').exists(): base = json.loads((R / 'versiones.json').read_text())
    ahora = datetime.now(ZoneInfo('Europe/Madrid')).strftime('%d/%m/%Y, %H:%M'); sale = {}
    for _, cs in COSAS:
        for f, _ in cs:
            ppt = f.endswith('.pptx')
            if ppt: p, hu, antes = abre_ppt(f)
            else: orig = (R / f).read_text(encoding='utf-8'); t = pestanas(orig); hu = huella_html(t)
            b = base.get(f)
            x = sale[f] = b if b and b['huella'] == hu else {'v': b['v'] + 1 if b else 1, 'fecha': ahora, 'huella': hu}
            if ppt:
                if antes != {txt(x)}: sella_ppt(f, p, x)
            else:
                n = re.sub(r'<body[^>]*>', lambda m: m[0] + pestanas(sello_html(f, x)), limpio_html(t), count=1)
                if f not in ALUMNOS: n = n.replace('<title>', NOINDEX + '<title>', 1)
                elif PROHIBIDO.search(n): raise SystemExit(f'{f} es de alumnos y enlaza a material del profesor: {PROHIBIDO.search(n)[0]}')
                if n != orig: (R / f).write_text(n, encoding='utf-8')
    (R / 'versiones.json').write_text(json.dumps(sale, ensure_ascii=False, indent=1), encoding='utf-8')
    filas = ''
    for g, cs in COSAS:
        filas += f'<h2>{g}</h2><div class="t"><table>' + ''.join(f'<tr><td><a href="{f}"{" download" if f.endswith("pptx") else ""}>{n}</a></td><td data-ver="{f}">versión {sale[f]["v"]} · {sale[f]["fecha"]}</td></tr>' for f, n in cs) + '</table></div>'
    (R / 'versiones.html').write_text(pestanas(f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{NOINDEX}<title>Última versión de cada cosa</title><link rel="icon" href="img/dron.svg">
<link rel="stylesheet" href="dia-a-dia/dia.css"><style>table{{border-collapse:collapse;width:100%}}td{{padding:12px 14px 12px 0;border-bottom:1px solid var(--linea)}}td:last-child{{text-align:right;font-weight:700}}h2{{margin:1.2em 0 .3em;font-size:28px}}main h1,main p,.t{{max-width:900px}}</style></head><body><main class="b">
<h1>Última versión de cada cosa</h1><p><b>En una página:</b> la versión está arriba del todo. Si es antigua, te avisa y te ofrece abrir la última.</p><p><b>En una presentación:</b> mira la esquina de abajo a la derecha y compárala con esta lista. Si no coincide, o si no lleva versión, descárgala otra vez.</p><p class="nota" id="est">Las horas son de Madrid.</p>{filas}
<p style="margin-top:32px"><a href="index_teacher.html">Entrada del profesor</a></p></main>
<script>function mira(){{fetch('versiones.json?t='+Date.now(),{{cache:'no-store'}}).then(function(r){{return r.json()}}).then(function(j){{document.querySelectorAll('[data-ver]').forEach(function(x){{var y=j[x.dataset.ver];if(y)x.textContent='versión '+y.v+' · '+y.fecha}});document.getElementById('est').textContent='Lista comprobada ahora mismo. Las horas son de Madrid.'}}).catch(function(){{document.getElementById('est').textContent='No se ha podido comprobar la lista. Recarga la página.'}})}}mira();setInterval(mira,60000)</script></body></html>'''), encoding='utf-8')
    return sale
if __name__ == '__main__':
    for f, x in sellar().items(): print(f'{txt(x)}  {f}')
