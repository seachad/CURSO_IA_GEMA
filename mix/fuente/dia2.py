"""python3 dia2.py: segunda sesión de los cursos de dia-a-dia (web y PPT), con los retos del mix."""
import re
import build as B
from build import *
import ppt as K
from ppt import caja, libre, tabla as ptabla, nums, dia, SU, AM, VE, TINTA, BL, I, Pt, C, Presentation
DIA = RAIZ.parent / 'dia-a-dia'

BANCO_JOVEN = '''Te doy movimientos inventados de una persona de 17 años: su tarjeta y el monedero de un juego, de septiembre a noviembre de 2026.

Primero dime cuántos movimientos has leído de cada uno.

1. Suscripciones: busca los pagos que se repiten solos, cada mes o cada año. Mira también las pruebas gratis que han pasado a ser de pago. Haz una tabla con el precio y lo que cuesta cada una en un año.
2. Gastos: haz una tabla por categoría con el total de los tres meses y la media al mes. Pasar dinero de la tarjeta al monedero no es un gasto. Las devoluciones se restan.
3. Dime tres cambios para ahorrar y cuánto se ahorra con cada uno en un año. No sabes qué usa de verdad, así que pregúntamelo.

Haz las cuentas con código si puedes.

MOVIMIENTOS:
''' + banco.junto_joven

def bloque(i, n, titulo, a, z):
    t = re.search(rf'<section class="b [a-z]*" id="{i}">.*?</section>', B.MIX, re.S).group(0)
    t = re.sub(r'<div class="papeles">.*?</div>', '', t, count=1, flags=re.S)
    t = re.sub(r'<p class="min">.*?</p>', f'<p class="min">Minutos {a} a {z}</p>', t, count=1)
    return re.sub(r'<h2>.*?</h2>', f'<h2>{n}. {titulo}</h2>', t, count=1)
joven = lambda n, a, z: f'<section class="b suave" id="r3"><p class="min">Minutos {a} a {z}</p><h2>{n}. ¿En qué se te va la paga?</h2><p>Una persona inventada tiene una tarjeta y el monedero de un juego. Apostad antes cuánto gasta al año en suscripciones.</p>' + pasos(
  ('Pide el análisis', copia(BANCO_JOVEN, 'largo')), ('Comprueba una cuenta', '<p>Suma con la calculadora las tres compras de skins. ¿Le sale lo mismo a la IA?</p>'),
  ('Haz la prueba con lo tuyo', '<p>Escribe tus suscripciones de memoria, con el precio, y pregúntale cuánto pagas en un año. No hace falta que subas nada del banco.</p>')) + '<div class="ojo"><p><b>Si un día usas tus movimientos reales,</b> hazlo con tus padres. Deja solo fecha, concepto e importe, y no des nunca claves ni números de tarjeta.</p></div>' + lleva('apunta en el móvil el día en que acaba cada prueba gratis.') + '</section>'

CURSOS = {
 'adultos': dict(t='IA para el día a día, segunda sesión: dinero, salud y ordenador', d='En una hora vais a cazar timos y suscripciones, entender un análisis de sangre y ver a un agente ordenar una carpeta.',
   plan=[(11, 'Timos', 'r2'), (19, 'Banco', 'r3'), (15, 'Análisis', 'r4'), (15, 'Agente', 'r5')], llevar=('timo', 'suscripciones', 'análisis', 'agente'), nota='Para hacerlo a la vez hace falta un ordenador y una cuenta gratuita de ChatGPT, Claude o Gemini.'),
 'adolescentes': dict(t='IA para el día a día, segunda sesión: timos, dinero y carpetas', d='En 45 minutos vais a cazar timos, descubrir en qué se va la paga y ver a un agente ordenar una carpeta.',
   plan=[(12, 'Timos', 'r2'), (15, 'La paga', 'r3'), (18, 'Agente', 'r5')], llevar=('timo', 'agente'), nota='Para hacerlo a la vez hace falta un ordenador y una cuenta gratuita de ChatGPT. Si eres menor, con permiso de tus padres.')}
TIT2 = dict(r2='¿Timo o no?', r3='¿Adónde se va el dinero?', r4='Entiende un análisis', r5='El agente que ordena la carpeta')
for c, v in CURSOS.items():
    m = 0; secs = ''; barra = '<ol class="plan">'; nav = ''
    for n, (d, nom, k) in enumerate(v['plan'], 1):
        secs += joven(n, m, m + d) if c == 'adolescentes' and k == 'r3' else bloque(k, n, TIT2[k], m, m + d)
        barra += f'<li class="reto" style="--m:{d}"><a href="#{k}"><b>{m}</b>{nom}</a></li>'; nav += f'<a href="#{k}">{n}. {nom}</a>'; m += d
    textos = ''.join(f'<h3>{t}</h3>{copia(x, "largo")}' for t, x in LLEVAR if any(p in t for p in v['llevar']))
    cuerpo = f'''<header class="b"><h1>{v["t"]}</h1><p>{v["d"]}</p><div class="fila"><a class="btn" href="#r2">Empezar</a><a class="btn claro" href="{c}.html">Ir a la primera sesión</a><a class="btn claro" href="https://view.officeapps.live.com/op/view.aspx?src=https%3A%2F%2Fseachad.github.io%2FCURSO_IA_GEMA%2Fdia-a-dia%2Fia-dia-a-dia-{c}-2.pptx" target="_blank" rel="noopener">Abrir la presentación</a><a class="btn claro" href="ia-dia-a-dia-{c}-2.pptx" download>Descargar la presentación</a></div><p class="nota">{v["nota"]} Si no tienes ordenador, síguelo en la pantalla compartida: cada ejercicio se resuelve entre todos.</p>{barra}</ol></header>
<nav aria-label="Secciones"><a href="../">Todos los cursos</a>{nav}<a href="#llevar">Para llevar</a></nav><main>{secs}<section class="b" id="final"><h2>La final, con Kahoot</h2>{KJ}<p>Son 5 minutos más: ocho preguntas sobre lo que habéis visto hoy.</p></section><section class="b suave" id="llevar"><h2>Textos para llevar</h2>{textos}</section></main>
<footer class="b nota"><p>IA para el día a día, curso para {c}. Los datos son inventados. Página revisada el 29 de diciembre de 2026.</p></footer>'''
    cuerpo = cuerpo.replace('El que vigila', 'Quien vigila')
    (DIA / f'{c}-2.html').write_text(pagina(v['t'], v['d'], B.enlaza(cuerpo)), encoding='utf-8')

    # Enlace y apartado de modelos en la primera sesión
    p = DIA / f'{c}.html'; h1 = p.read_text(encoding='utf-8')
    h1 = re.sub(r'\n<!-- hoy -->.*?<!-- /hoy -->\n', '\n', h1, flags=re.S).replace('<a href="#hoy">Las IA de hoy</a>', '').replace(f'<a href="{c}-2.html">Segunda sesión</a>', '')
    hoy = f'''
<!-- hoy -->
<section class="b" id="hoy">
  <p class="min">Antes de empezar: 8 minutos</p>
  <h2>Las IA de hoy</h2>
  {KJ}
  <div class="dos"><div><h3>Ya pueden</h3><ul>{"".join(f"<li>{t}.</li>" for t, s, _ in PUEDE if s)}</ul><p class="nota">Casi todo esto pide un plan de pago.</p></div><div><h3>Todavía no pueden</h3><ul>{"".join(f"<li>{t}.</li>" for t, s, _ in PUEDE if not s)}</ul></div></div>
  <p><b>La aplicación</b> es donde escribes. <b>El modelo</b> es la IA que te contesta por dentro. Estos modelos se llaman LLM, «grandes modelos de lenguaje».</p>
  <dl>{"".join(f"<div><dt>{a}</dt><dd>De {b}. Modelo gratis: <b>{g}</b>. Más capaces, de pago: <b>{x}</b>. {e}</dd></div>" for a, b, g, x, e in [(q[0], q[1], q[2] if q[0] != "Gemini" else "lo elige la aplicación, por ejemplo Helium", q[3], q[4].replace(" La usan hoy los adolescentes.", "")) for q in MODELOS])}<div><dt>Otras</dt><dd>{"; ".join(f"{a} ({b}), {x}" for a, b, x in OTROS)}.</dd></div></dl>
  <p class="nota" style="margin-top:18px">Comprobado el 29 de diciembre de 2026. Los nombres cambian a menudo.</p>
</section>
<!-- /hoy -->
'''
    h1 = h1.replace('\n<section class="b" id="ideas">', hoy + '<section class="b" id="ideas">', 1)
    h1 = h1.replace('<a href="#ideas">Cinco ideas</a>', '<a href="#hoy">Las IA de hoy</a><a href="#ideas">Cinco ideas</a>', 1).replace('<a href="#despues">Después</a></nav>', f'<a href="#despues">Después</a><a href="{c}-2.html">Segunda sesión</a></nav>', 1)
    p.write_text(h1, encoding='utf-8')

    # PPT de la segunda sesión
    K.P = Presentation(); K.P.slide_width, K.P.slide_height = I(13.333), I(7.5); K.TIT = K.P.slide_layouts[5]
    ph = K.TIT.placeholders[0]; ph.left, ph.top, ph.width, ph.height = I(.7), I(.45), I(11.9), I(.95)
    mm = {}; m = 0
    for d, _, k in v['plan']: mm[k] = f'MINUTO {m} A {m + d}. '; m += d
    s = dia(v['t'], 'Antes de empezar. Pega o proyecta el enlace y que todos abran la web: seachad.github.io/CURSO_IA_GEMA/dia-a-dia/' + c + '-2.html', TINTA, BL)
    t = s.shapes.title; t.left, t.top, t.width, t.height = I(.6), I(1.4), I(11.5), I(2.2); t.text_frame.paragraphs[0].runs[0].font.size = Pt(46)
    libre(s, .7, 4, 11.5, 1.2, ['Abre esta página:', f'**seachad.github.io/CURSO_IA_GEMA/dia-a-dia/{c}-2.html**'], 24, BL)
    corto = ['«Mamá, este es mi número nuevo. ¿Me haces un bizum de 480 €?»', '«Paquete retenido. Paga 1,79 € antes de 24 h.»', '«Código 482913 para tu compra. No lo compartas.»', '«120 € al día por dar “me gusta”. Alta: 25 €.»', '«Le recordamos su cita con el dentista mañana.»', 'Un amigo: «Te va a llegar un código, ¿me lo pasas?»']
    s = dia('1. ¿Timo o no?', mm['r2'] + 'Lanza en Kahoot «¿Estafa o mensaje legítimo?» (es el kahoot 2 del mix). Después de cada mensaje, di la señal que lo delata. Luego pegan el texto de la web y comparan. Si Kahoot falla, usa la última diapositiva, que está oculta.\n' + '\n'.join(f'{i}. {x[2]}: {x[3]}' for i, x in enumerate(MENSAJES, 1)))
    K.kahoot(s, 'Seis mensajes: timo, fiable o depende.')
    def reserva():
      s = K.reserva('1. ¿Timo o no?', '')
      for i, x in enumerate(corto): caja(s, .7 + (i % 3) * 4.05, 1.7 + (i // 3) * 2.2, 3.8, 2, [f'**{i + 1}**', x], SU, 20)
    libre(s, .7, 6.2, 11.9, .8, 'Con dinero o códigos, **llama tú al número de siempre.** Ayuda gratis: 017.', 22)
    sen = ['Número nuevo, prisa y dinero', 'El cebo es el importe pequeño', '¿Estabas comprando? Si no, llama al banco', 'Nadie serio te cobra por trabajar', 'Sin enlace, sin datos y sin dinero', 'Le han robado la cuenta']
    s = dia('Las señales de cada mensaje', mm['r2'] + 'Pregunta quién ha acertado los seis. Después, la IA.')
    for i, x in enumerate(MENSAJES): caja(s, .7 + (i % 3) * 4.05, 1.7 + (i // 3) * 2.2, 3.8, 2, [f'**{i + 1}. {x[2]}**', sen[i]], {'Timo': C('FFD9D1'), 'Fiable': VE, 'Depende': AM}[x[2]], 20)
    libre(s, .7, 6.2, 11.9, .8, 'La IA no sabe quién lo envía. Ve señales, nada más.', 22)
    if c == 'adultos':
        s = dia('2. ¿Adónde se va el dinero?', mm['r3'] + 'Son 97 movimientos inventados. Videomar está pagado dos veces, EditaFoto era una prueba gratis y el antivirus se cobra una vez al año.')
        nums(s, ['**Caza las suscripciones.** Hay una pagada dos veces y una prueba gratis que dejó de serlo.', '**Clasifica y compara.** Por categoría y por proveedor, 2025 frente a 2026.', '**Comprueba una suma** con la calculadora.'], 1.8, paso=1.2, tam=26)
        caja(s, .7, 5.5, 11.9, 1.1, '**En casa:** copia del extracto, solo fecha, concepto e importe. Sin nombres, sin número de cuenta y nunca las claves.', AM, 22, medio=True)
        s = dia('Dos bajas ahorran 275,76 € al año', mm['r3'] + f'Totales de tres meses: {R["total"]["a"]} € en 2025 y {R["total"]["b"]} € en 2026.')
        ptabla(s, .7, 1.6, 6.4, [3.4, 1.4, 1.6], [['Suscripción', 'Al mes', 'Al año']] + [['**Videomar, dos veces**', '2 × 13,99', '335,76'], ['Gimnasio Forma', '34,90', '418,80'], ['Musicazo', '17,99', '215,88'], ['JuegoPass', '12,99', '155,88'], ['**EditaFoto, era gratis**', '8,99', '107,88'], ['**Antivirus, anual**', '', '64,99'], ['NubeFotos', '2,99', '35,88']], 18, .55)
        ptabla(s, 7.4, 1.6, 5.2, [2.2, 1.4, 1.6], [['Tres meses, en €', '2025', '2026']] + [['Suscripciones' if x['n'] == 'Suscripción' else x['n'], x['a'], x['b']] for x in R['cat']] + [['**Total**', f'**{R["total"]["a"]}**', f'**{R["total"]["b"]}**']], 17, .55)
        s = dia('3. Entiende un análisis', mm['r4'] + 'Esto no sustituye al médico. Potasio: la muestra está hemolizada y puede salir más alto; se pregunta pronto si se repite. Hemoglobina, VCM y ferritina se miran juntos.')
        ptabla(s, .7, 1.7, 5.9, [2.5, 1.7, 1.7], [['Prueba (inventada)', 'Resultado', 'Rango'], ['Hemoglobina *', '11,6', '12,1 a 15,1'], ['VCM *', '77', '79 a 95'], ['Ferritina *', '8', '13 a 150'], ['Colesterol LDL *', '131', 'menos de 100'], ['Potasio *', '5,4', '3,7 a 5,2']], 18, .55)
        libre(s, .7, 5.2, 5.9, .6, 'Nota del laboratorio: muestra hemolizada.', 18)
        caja(s, 6.9, 1.7, 5.7, 3.95, ['**Dónde dejar tus informes**', 'El original, en tu ordenador.', 'A la IA, una copia con los datos personales tapados.', 'Una consulta suelta: chat temporal.', 'Para seguir la evolución: un proyecto solo tuyo.', 'Al acabar, borra el chat.'], AM, 20)
        libre(s, .7, 6.05, 11.9, .8, 'Pide fuentes de prestigio y abre una. Decide el médico. **Urgencias: 112.**', 24)
    else:
        J = banco.JOVEN
        s = dia('2. ¿En qué se te va la paga?', mm['r3'] + f'Suscripciones en tres meses: {J["subs"]} €. Comida: {J["comida"]} €. Skins: {J["skins"]} €. Total: {J["total"]} €. Las recargas del monedero no son gasto y la camiseta se devolvió.')
        nums(s, ['**Apuesta:** ¿cuánto gasta al año en suscripciones?', '**Pide el análisis** y busca la prueba gratis que dejó de serlo.', '**Suma las skins** con la calculadora.'], 1.8, paso=1.2, tam=26)
        caja(s, .7, 5.5, 11.9, 1.1, 'Las pruebas gratis avisan poco: apunta el día en que acaban.', AM, 24, medio=True)
        s = dia(f'Paga {J["anual"]} € al año en cuatro suscripciones', mm['r3'] + 'Compara con las apuestas. La prueba gratis que dejó de serlo es EditaFoto.')
        ptabla(s, .7, 1.7, 11.9, [6.3, 2.8, 2.8], [['Suscripción', 'Precio', 'Al año']] + [['Musicazo', '5,99 al mes', '71,88'], ['JuegoPass', '12,99 al mes', '155,88'], ['**EditaFoto, era gratis**', '8,99 al mes', '107,88'], ['**NubeApuntes, anual**', '19,99 al año', '19,99']], 22, .7)
        libre(s, .7, 5.6, 11.9, .8, f'Y en skins, {J["skins"]} € en tres meses.', 24)
    n = len(v['plan'])
    s = dia(f'{n}. Un chat contesta, un agente hace', mm['r5'] + 'Quien da la clase lanza el agente y lee el plan en voz alta. Trampas: «Documento1 (1)» está repetido; «apuntes (1)», no; «trabajo_final» es más nuevo que el «DEFINITIVO».')
    caja(s, .7, 1.7, 5.8, 2.3, ['**El chat**', 'Solo ve los nombres de los archivos.', 'Propone un orden. Lo haces tú.'], SU, 24); caja(s, 6.8, 1.7, 5.8, 2.3, ['**El agente**', 'Abre los 19 archivos, enseña un plan y espera permiso. Luego lo hace.'], AM, 24)
    for i, l in enumerate(['Dale una copia, no el original.', 'Pídele el plan antes de que toque nada.', 'No le dejes borrar.']): caja(s, .7 + i * 4.05, 4.5, 3.8, 1.5, l, VE, 24, neg=True, medio=True)
    s = dia('La final: Kahoot', 'Son 5 minutos más, después del agente. Lanza en Kahoot «' + ('¿Lo sabes todo? Dinero... (es el kahoot 3 del mix)' if c == 'adultos' else 'Adolescentes, sesión 2: la final') + '». Si no hay tiempo, sáltala.')
    K.kahoot(s, 'Ocho preguntas sobre lo que habéis visto hoy.')
    reserva()
    K.P.core_properties.author = ''; K.P.core_properties.title = v['t']; K.P.save(DIA / f'ia-dia-a-dia-{c}-2.pptx')
print('dia2 hecho')
if __name__ == '__main__': import version; version.sellar()
