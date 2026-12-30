"""python3 build.py: genera ../index.html, ../ensayo.html y ../datos/. Cada página es un solo archivo."""
import base64, json, re, subprocess, sys
from html import escape as h
from pathlib import Path
from textos import *
import banco, carpeta
AQUI = Path(__file__).parent
subprocess.run([sys.executable, AQUI / 'banco.py'], check=True, stdout=subprocess.DEVNULL)
carpeta.crear(RAIZ / 'datos' / 'carpeta-desordenada.zip')
css = (AQUI / 'base.css').read_text() + (AQUI / 'mix.css').read_text(); js = (AQUI / 'mix.js').read_text()

copia = lambda t, extra='', de='': f'<div class="copia {extra}"><pre{f" data-de={chr(34)}{de}{chr(34)}" if de else ""}>{h(t)}</pre></div>'
pasos = lambda *x: '<ol class="pasos">' + ''.join(f'<li><h3>{t}</h3>{c}</li>' for t, c in x) + '</ol>'
lleva = lambda t: f'<div class="lleva"><p><b>Para tu día a día:</b> {t}</p></div>'
PAPEL = {  # qué hace todo el grupo en cada reto. Sin equipos: lo pidió Fernando
 'r1': 'Decid lo que sabéis de la persona y poned nota a cada idea, del 0 al 10.',
 'r2': 'Cada uno vota en Kahoot desde su móvil: timo, fiable o depende.',
 'r3': 'Apostad cuántas suscripciones hay. Después, sumad con la calculadora.',
 'r4': 'Elegid una conclusión, abrid el enlace y buscad la frase.',
 'r5': 'Dictad una regla, revisad el plan y decid si le damos permiso.',
 'r6': 'Con ordenador, haz el tuyo. Si solo miras, di cuál resolvemos en pantalla.',
 'x1': 'Contestad a las preguntas de la IA y haced las cuentas.',
 'x2': 'Quien conozca el tema busca los errores. El resto contesta a las preguntas.'}
KJ = '<p><b>Se juega con Kahoot:</b> abre <a href="https://kahoot.it">kahoot.it</a> en el móvil, escribe el PIN que verás en pantalla y ponte un mote. No hace falta cuenta.</p>'
def papeles(k): return f'<div class="papeles"><p class="ad"><b>Para todos</b>{PAPEL[k]}</p></div>'
rango = lambda i: '<p class="min">Minutos {} a {}</p>'.format(*minutos(i))
sec = lambda i, t, c, cl='': f'<section class="b {cl}" id="{i}">{rango(i) if any(i == p[2] for p in PLAN) else ""}<h2>{t}</h2>{c}</section>'
def baja(nombre, texto): return f'<a class="btn claro" download="{nombre}" href="data:text/csv;charset=utf-8;base64,{base64.b64encode((chr(0xfeff) + texto).encode()).decode()}">Descargar {nombre}</a>'
def tabla(cab, filas, cl=''): return f'<div class="tabla"><table class="{cl}"><thead><tr>' + ''.join(f'<th>{c}</th>' for c in cab) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>' for f in filas) + '</tbody></table></div>'
plan = '<ol class="plan">'
for n, t, k in PLAN: a, z = minutos(k); plan += f'<li style="--m:{n}"{" class=reto" if k[0] == "r" else ""}><a href="#{k}"><b>{a}</b>{(lambda x: x[0].upper() + x[1:] if x[0] != '¿' else '¿' + x[1:].capitalize())(t.split(': ')[-1]) if k[0] == 'r' else t}</a></li>'
plan += '</ol>'
modelos = tabla(['Aplicación', 'Empresa', 'Modelo gratis', 'Modelos más capaces, de pago', 'Destaca en'], [(f'<b>{a}</b>', b, c, d, e) for a, b, c, d, e in MODELOS])

def pagina(titulo, desc, cuerpo, extra=''):
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title><meta name="description" content="{desc}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath fill='%23ffd166' d='M0 0h16v32H0z'/%3E%3Cpath fill='%23b9ef5a' d='M16 0h16v32H16z'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Bricolage+Grotesque:wght@700&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
{cuerpo}
<script>{extra}
{js}</script></body></html>'''

HUECOS = [('edad', 'Edad', '17'), ('euros', 'Presupuesto máximo, en euros', '25'), ('hace', 'Qué hace en su tiempo libre', 'baloncesto'), ('aprende', 'Qué ha empezado o quiere aprender', 'cocinar'), ('no', 'Qué tiene ya o no quiere', 'ya tiene auriculares')]
form1 = '<div class="campos" data-form="r1">' + ''.join(f'<label>{t}<input name="{n}" data-hueco="{h(HUECO1[n])}" placeholder="Por ejemplo: {p}"></label>' for n, t, p in HUECOS) + '</div>'
opc = lambda x: ''.join(f'<option>{t}</option>' for t in x)
form5 = f'<div class="campos" data-form="r5"><label>Tema<select name="tema" data-hueco="[tema]"><optgroup label="Para que aprenda el adolescente">{opc(TEMAS_A)}</optgroup><optgroup label="Para que aprenda el adulto">{opc(TEMAS_J)}</optgroup></select></label><label>Edad de quien aprende<input name="edad" data-hueco="[edad]" placeholder="Por ejemplo: 17"></label></div>'

cuerpo = f'''<header class="b" id="arranque"><div class="dos"><div>
<h1>IA mix: seis retos para todos</h1>
<p>Por videollamada, adultos y adolescentes juntos. En menos de dos horas vais a cazar timos y suscripciones olvidadas, entender un análisis y ver a un agente ordenar una carpeta. Y os lleváis los textos para usarlos en casa.</p>
<div class="fila"><a class="btn" href="#puede">Empezar</a><a class="btn claro" href="#llevar">Textos para llevar</a></div>
<p class="nota">Puedes hacer los retos a la vez en tu ordenador, con una cuenta gratuita de ChatGPT, o seguirlos en pantalla. Ten el móvil a mano para jugar con Kahoot. Los adultos también pueden usar Claude o Gemini.</p></div>
<div><div class="equipo"><div class="ad"><b>Di lo que piensas</b><p>En voz alta: qué escribimos y qué te parece la respuesta.</p></div><div class="jo"><b>Busca los fallos</b><p>Si algo no te cuadra, dilo en voz alta.</p></div></div>
<p style="margin-top:20px"><b>Los retos son para todos y se resuelven juntos.</b> Se vota con Kahoot en el móvil y lo demás se dice de viva voz. Si algo no cuadra, se para y se comprueba.</p></div></div></header>
<nav aria-label="Secciones"><a href="../">Todos los cursos</a><a href="#puede">¿Puede?</a><a href="#quien">Quién es quién</a><a href="#r1">1. Regalo</a><a href="#r2">2. Timos</a><a href="#r3">3. Banco</a><a href="#r4">4. Análisis</a><a href="#r5">5. Agente</a><a href="#r6">6. Lo tuyo</a><a href="#cierre">Cierre</a><a href="#x1">Extras</a><a href="#llevar">Para llevar</a></nav>
<main>
<section class="b suave"><h2>El plan</h2><p>El número es el minuto en que empieza cada parte. Los retos van en amarillo. Abre una conversación nueva con la IA en cada uno.</p>{plan}</section>
''' + sec('puede', '¿Puede o no puede?', '' + KJ + '<p>¿Qué cosas puede hacer ya una IA y cuáles no? Vota antes de que se explique. Las respuestas se comentan en pantalla.</p>') + \
sec('quien', 'Quién es quién', f'''<p><b>La aplicación</b> es donde escribes. <b>El modelo</b> es la IA que te contesta por dentro. Los modelos como estos se llaman LLM, «grandes modelos de lenguaje». Cada empresa tiene los suyos, con nombres propios.</p><h3>¿De quién es cada nombre?</h3>{KJ}''', 'suave') + \
sec('r1', 'Reto 1: el regalo que sí acierta', papeles('r1') + form1.join(['', '']) .replace('<div class="campos"', '<p>La persona del regalo es una persona voluntaria. Los demás decís lo que creéis saber. Sin nombres.</p><div class="campos"') + pasos(
 ('Pide el regalo sin contar nada', copia(R1A, de='r1') + '<p>Poned nota a cada idea, del 0 al 10.</p>'),
 ('Abre otro chat y cuéntale lo que sabes', copia(R1B, de='r1') + '<p>Contestad a sus preguntas entre todos.</p>'),
 ('Vuelve a poner nota', '<p>¿Cuánto ha subido? ¿Qué ha cambiado entre un chat y el otro?</p>')) + lleva('cuando una respuesta sea sosa, no la descartes. Dale cinco datos y pídele que te haga tres preguntas.')) + \
sec('r2', 'Reto 2: ¿timo o no?', papeles('r2') + KJ + '<p>Votad los seis mensajes sin ayuda de la IA. Todos son inventados.</p><ol class="chat">' +
 ''.join(f'<li><small>{a}</small>{h(t)}<div class="votos" role="group" aria-label="Tu voto">' + ''.join(f'<button class="mini" type="button" aria-pressed="false">{v}</button>' for v in ('Timo', 'Fiable', 'Depende')) + '</div></li>' for a, t, *_ in MENSAJES) + '</ol>' + pasos(
 ('Pregunta ahora a la IA', copia(TIMO_A, 'largo')), ('Comparad', '<p>¿En cuál no coincidís? ¿Quién tiene razón? Las respuestas se ven en pantalla al acabar.</p>')) +
 lleva('guarda el texto <a href="#llevar">«¿Es un timo?»</a> y compártelo con quien más mensajes de estos recibe en casa.')) + \
sec('r3', 'Reto 3: ¿adónde se va el dinero?', papeles('r3') + f'<p>Una familia inventada tiene cuentas en dos bancos. Os damos los mismos tres meses de dos años. Buscad qué paga sin darse cuenta y qué ha subido.</p>' + pasos(
 ('Caza las suscripciones', '<p>Pegad el texto entero: ya lleva los movimientos.</p>' + copia(BANCO_A, 'largo') + '<p>¿Cuántas habéis encontrado? ¿Hay alguna que os sorprenda?</p>'),
 ('Clasifica los gastos y compara los años', '<p>En el mismo chat:</p>' + copia(BANCO_B)),
 ('Comprueba una cuenta', '<p>Pedidle las líneas y sumadlas con la calculadora.</p>' + copia(BANCO_C))) +
 f'<details><summary>Prefiero usar los archivos</summary><p>Son los mismos movimientos, un archivo por banco. Se abren también con Excel. ChatGPT gratis deja subir unos 3 archivos al día.</p><div class="fila">{baja("banco-norte.csv", banco.csvA)}{baja("caja-sur.csv", banco.csvB)}</div></details>' +
 '''<h3 style="margin-top:28px">En casa, con tu banco</h3><div class="ojo"><ul style="margin:0"><li>Descarga los movimientos desde la web de tu banco, en Excel o CSV. Pide los mismos meses de este año y del anterior.</li><li>Trabaja con una copia. Deja solo tres columnas: fecha, concepto e importe.</li><li>Borra el número de cuenta, los nombres de personas, los bizums y todo lo que hable de salud.</li><li>En los ajustes de datos de tu IA, desactiva que use tus chats para mejorar el modelo.</li><li>No le des nunca la contraseña ni las claves del banco.</li></ul></div>''' + copia(BANCO_CASA, 'largo') + lleva('repítelo cada tres meses. Antes de cancelar algo, mira si hay permanencia.'), 'suave') + \
sec('pausa', 'Pausa: cinco minutos', '<p>Cámaras apagadas. Volvemos enseguida.</p>', 'oscuro') + \
sec('r4', 'Reto 4: entiende un análisis', papeles('r4') + '<p>Una analítica inventada, con cinco asteriscos. La IA no hace de médico: os ayuda a <b>entenderla y a llegar a la consulta con buenas preguntas</b>.</p>' + pasos(
 ('Pide la explicación con fuentes', '<p>Este es el texto que hace el trabajo. Ya lleva el informe.</p>' + copia(SALUD_A) + '<p>Si no busca en internet, activad la búsqueda en el menú «+» y repetid.</p>'),
 ('Abrid una fuente', '<p>Elegid una conclusión, abrid el enlace y buscad la frase. ¿Existe la página? ¿Dice lo mismo? Si no encontráis la frase, pedidle esto:</p>' + copia(SALUD_B) + '<p>Para comparar: ' + ' · '.join(f'<a href="{u}">{t}</a>' for t, u in FUENTES_SALUD) + ', de MedlinePlus.</p>'),
 ('Decidid qué valores mirar', '<p>¿Os fiáis igual de los cinco valores con asterisco? Decid por qué.</p>')) +
 '''<h3>En casa, con tu informe: dónde dejarlo</h3><div class="ojo"><ul style="margin:0"><li><b>El original se queda en tu ordenador,</b> en una carpeta con la fecha: «Salud / 2026-12-30 análisis».</li><li><b>Haz una copia y tapa</b> nombre, DNI, número de historia, tarjeta sanitaria, dirección, centro, médico y códigos de barras. Deja edad, sexo, valores, rangos y notas.</li><li><b>Para una consulta suelta,</b> usa un chat temporal: pega el texto o sube la copia tapada. Al cerrarlo no queda en tu historial.</li><li><b>Para seguir la evolución,</b> crea un proyecto llamado «Análisis» y sube solo las copias tapadas. No lo compartas.</li><li>En los ajustes de datos, desactiva que usen tus chats para mejorar el modelo. Borra el chat cuando acabes.</li><li>Los informes de otra persona, solo con su permiso. Si eres menor, con tus padres.</li></ul></div><p class="nota">ChatGPT tiene un apartado de salud que se conecta con historiales médicos. Según <a href="https://openai.com/index/health-in-chatgpt/">OpenAI</a>, hoy solo está en Estados Unidos y para mayores de 18.</p>''' + copia(SALUD_CASA, 'largo') + lleva('sirve también para un informe o un prospecto. Decide siempre el médico. Si te encuentras mal, no esperes a la IA. Llama, y al 112 si es una urgencia.'), 'suave') + \
sec('r5', 'Reto 5: el agente que ordena la carpeta', papeles('r5') + f'<p>Un chat contesta. <b>Un agente hace:</b> abre archivos, los mueve y crea documentos en el ordenador. Aquí hay {len(NOMBRES)} archivos de casa y de clase, todos revueltos.</p>' + pasos(
 ('Primero, un chat normal', '<p>Solo ve los nombres. ¿Cuánto acierta?</p>' + copia(CHAT_CARPETA, 'largo')),
 ('Poned vuestra regla', '<p>Entre todos, añadid una regla para el agente. Por ejemplo: «los papeles con dinero, en una subcarpeta».</p>'),
 ('Mirad al agente en la pantalla compartida', '<p>Comprobad tres cosas: que no falte ninguno, cuál es el trabajo más nuevo y si «apuntes (1)» estaba repetido.</p>' + copia(AGENTE_A))) +
 '''<details><summary>Quiero probarlo en casa</summary><p>Hace falta una aplicación instalada en el ordenador. Dos opciones:</p><ul><li><b>ChatGPT para Windows</b>, que incluye Codex. La <a href="https://learn.chatgpt.com/codex/pricing">cuenta gratuita</a> entra con un uso limitado.</li><li><b>Claude para Windows</b>, con Cowork. Pide un <a href="https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork">plan de pago</a> y tener 18 años.</li></ul><p>Los menores, con su familia delante.</p></details><div class="fila"><a class="btn claro" href="datos/carpeta-desordenada.zip" download>Descargar la carpeta de prueba</a></div>''' + lleva('descargas, fotos, papeles del coche o apuntes del curso.')) + \
sec('r6', 'Reto 6: ahora, lo tuyo', papeles('r6') + '<p>Elegid un problema real vuestro. Los textos se adaptan.</p><div id="casos"><fieldset class="casos"><legend>¿Qué os vendría bien resolver hoy?</legend>' +
 ''.join(f'<label><input type="radio" name="caso" id="caso-{c["id"]}" value="{c["id"]}"><span><b>{c["nombre"]}</b>{c["corto"]}</span></label>' for c in CASOS) + '</fieldset><label class="hecho"><input type="checkbox" id="propio">Voy a usar mis propios datos, no el ejemplo</label></div><p><b>Qué hace falta:</b> <span id="necesitas"></span> Quitad los datos privados.</p>' + pasos(
 ('Haz el encargo', '<div class="copia largo"><pre id="p6"></pre></div>'), ('Busca el error que más duele', copia(R6B) + '<p>Abrid los datos y leed esa frase vosotros.</p>'),
 ('Llévate tu ficha', copia(R6C) + '<p>Guardadla en las notas del móvil. La próxima vez, la pegas al principio y no empiezas de cero.</p>')) + lleva('cambia el problema y repite. Los tres pasos valen para casi todo.'), 'suave') + \
sec('cierre', 'Una frase cada uno', '''<div class="dos"><ul><li>Dila en voz alta, por turnos.</li><li>¿Qué os ha sorprendido?</li><li>¿Qué error le pillasteis a la IA?</li><li>¿Qué vais a usar esta semana?</li></ul><ul><li><b>Protege los datos</b>, los tuyos y los de los demás.</li><li><b>Pagar, firmar, enviar o entregar</b> lo decides tú.</li><li><b>En salud, impuestos y leyes,</b> úsala para entender y preparar preguntas. Decide con un profesional.</li></ul></div>''') + \
'<div class="b oscuro"><h2 style="margin:0">Retos extra, para casa o si sobra tiempo</h2></div>' + sec('x1', 'Extra: el sábado imposible', papeles('x1') + '<p>Una familia de tres generaciones quiere salir el sábado. Hay cosas que no cuadran. Antes de preguntar a la IA, leed los datos y apostad cuántos problemas hay.</p>' + pasos(
 ('Pide el plan, pero que pregunte antes', copia(SAB_A, 'largo') + '<p>Contestad con el número o la letra. Si no lo sabéis, coged la recomendada.</p>'),
 ('Pide una segunda opinión en otro chat', '<p>El chat nuevo no ha hecho el plan, así que lo mira con otros ojos. Copiad el plan en su hueco.</p>' + copia(SAB_B, 'largo')),
 ('Decidid vosotros', '<p>¿Qué fallos son de verdad? La segunda IA también se equivoca. Sumad el coste con la calculadora.</p>')) + lleva('para viajes, cumpleaños o la semana de la familia. Primero que pregunte, luego que trabaje y al final que otro chat lo critique.'), 'suave') + \
sec('x2', 'Extra: el que sabe corrige a la IA', papeles('x2') + '<p>Elegid un tema que uno de los dos conozca bien y el otro no. La IA lo explica, el que no sabe contesta y <b>el que sí sabe pilla los errores</b>.</p>' + form5 + pasos(
 ('Pide la explicación', copia(PROF_A, de='r5')), ('Contesta quien está aprendiendo', '<p>Sin ayuda. Fallar también sirve.</p>'),
 ('El experto da su veredicto', '<p>¿Qué ha explicado bien? ¿Qué falta o no es exacto? Si os da tiempo, cambiad los papeles con otro tema.</p>')) + lleva('sirve para estudiar un examen y para entender un papel. ')) + \
sec('llevar', 'Textos para llevar', '<p>Guarda esta página en favoritos. Copia, rellena los huecos y listo.</p>' + ''.join(f'<h3>{t}</h3>{copia(x, "largo")}' for t, x in LLEVAR), 'suave') + \
'</main><footer class="b nota"><p>IA mix. Los nombres de modelos, los menús y los límites cambian a menudo; esta página se revisó el 29 de diciembre de 2026. Los datos de los retos son inventados.</p></footer>'
MIX = cuerpo
# ---------- Conceptos: solo en el mix, fuera de r2 a r5 para que dia2.py no los copie a las segundas sesiones ----------
def quita(a, b, n=1):
    global cuerpo
    assert cuerpo.count(a) == n, (cuerpo.count(a), a[:80]); cuerpo = cuerpo.replace(a, b)
defs = lambda xs: '<dl class="palabras">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in xs) + '</dl>'
CONCEPTO_WEB = {  # id: (título, texto que va también en los apuntes, lo que solo va en la página)
 'tokens': ('Tokens: así escribe un modelo', '<p>Un modelo no busca la respuesta en una lista. <b>Calcula qué trocito de texto viene después</b>, lo escribe y vuelve a empezar. Cada trocito es un <b>token</b>.</p><ul><li>Un token puede ser una palabra corta o parte de una larga. Para hacerte una idea, son <b>unas 4 letras</b>.</li><li>Se cuentan los que envías y los que te responde.</li><li>Lo más probable no siempre es lo cierto. Por eso a veces inventa y suena muy segura.</li></ul>',
  '<div class="cuenta"><label for="tk"><b>Cuenta tus tokens.</b> Escribe o pega un texto. No sale de tu navegador.</label><textarea id="tk" rows="4">Mañana desayuno café con</textarea><p id="tk-n" role="status"></p><div class="barra"><i id="tk-b"></i></div><p class="nota">Es una estimación: 4 letras por token. Con números o en español suelen salir más.</p></div>'),
 'contexto': ('Contexto: todo lo que la IA tiene delante', '<p>Es todo lo que el modelo tiene delante al contestarte: tus instrucciones, lo que ya habéis hablado, los archivos y tu pregunta. <b>Si no está ahí, no lo sabe.</b></p><p>Tiene un límite y se mide en tokens. En ChatGPT gratis son unos 27.000 en el modo rápido, según su <a href="https://chatgpt.com/pricing/">página de precios</a>.</p><div class="dos"><div><h3>Si el chat es muy largo</h3><p>El contexto se llena. Lo antiguo se queda fuera o pesa menos, y la IA se contradice u olvida lo que le dijiste.</p></div><div><h3>Qué hacer</h3><p>Un tema, un chat. Cuando se líe, pide un resumen y sigue en un chat nuevo.</p></div></div>' + copia(RELEVO), '<p>En el reto 1 no cambiasteis de IA. <b>Cambiasteis el contexto.</b></p>'),
 'costes': ('Qué cuesta: gratis, suscripción o API', tabla(['Forma', 'Cómo se paga', 'Para qué'], [('<b>Gratis</b>', 'Sin dinero, con límites de uso y de modelo', 'Empezar y casi todo lo de hoy'), ('<b>Suscripción</b>', 'Una cuota fija, unos 20 € al mes', 'Mejores modelos, más uso y agentes'), ('<b>API</b>', 'Por tokens, como un taxímetro', 'Que un programa o una web use el modelo por dentro')]) + '<p>La suscripción no incluye la API: se paga aparte. Un modelo sencillo cuesta mucho menos que el más capaz, y para ordenar una lista suele bastar.</p><p><b>Un ejemplo.</b> La pregunta del banco son unos 1.100 tokens. Si la respuesta ocupa otros 1.000, por la API de OpenAI cuesta unos 0,0006 dólares con su modelo más barato y unos 0,05 con el más capaz. Hacerla mil veces: 0,61 o 48,80 dólares. Es una estimación con los <a href="https://developers.openai.com/api/docs/pricing">precios del 30 de diciembre de 2026</a>; razonar gasta más tokens.</p>', ''),
 'instrucciones': ('Prompt, instrucciones y skill', '<p>Son tres formas de pedirle algo. Cambia <b>cuándo se aplica</b> cada una.</p>' + tabla(['Qué es', 'Cuándo se aplica', 'Ejemplo'], [('<b>Prompt</b>', 'Ahora, en este mensaje', '«Explícame este análisis»'), ('<b>Instrucciones</b>', 'Siempre, en todos tus chats o en los de un proyecto', '«Háblame claro. Si no estás seguro, dilo»'), ('<b>Skill</b>', 'Solo cuando toca esa tarea', '«Cuando te pase un análisis, sigue estos pasos»')]) + '<h3>Así es una skill por dentro</h3><p>Es texto, no hay que programar. Tiene un nombre, cuándo se usa y los pasos. Con el «cuándo se usa», la IA decide si la carga. Hasta entonces no ocupa contexto.</p>' + copia(SKILL_EJ) + '<p><b>Dónde se guardan en ChatGPT.</b> Las instrucciones, en Configuración, Personalización. Las skills, en Plugins, pestaña Skills. Claude también tiene las dos. Si no te aparecen, guarda el texto en una nota y pégalo al empezar.</p>',
  '<h3>¿Qué es cada una?</h3><ul><li>«Háblame sin rodeos».</li><li>«Hazme la lista de la compra».</li><li>«Cada vez que te pase una factura, haz esta tabla».</li></ul>'),
 'agente': ('Agente: un modelo con herramientas', '<p>Un chat te dice cómo se hace. <b>Un agente lo hace.</b> Recibe un objetivo y repite tres pasos hasta acabar:</p><ol class="vuelta"><li><b>Decide</b> el paso siguiente.</li><li><b>Actúa</b> con una herramienta: archivos, navegador, correo o un programa.</li><li><b>Mira</b> si ha salido bien. Si necesita permiso, te lo pide.</li></ol><p>Por dentro usa todo lo de hoy: un modelo, el contexto, tus instrucciones y, si hacen falta, skills. Cada vuelta gasta tokens. Por eso los agentes suelen pedir un plan de pago o tener un uso limitado.</p>', ''),
 'palabras': ('Ocho palabras que ya entendéis', defs(PALABRAS), '')}
def concepto(k):
    t, x, y = CONCEPTO_WEB[k]
    if k == 'palabras': return f'<section class="b concepto" id="c-{k}"><h2>{t}</h2>{x}</section>'
    a = minutos(CONCEPTOS[k][0])[0] + CONCEPTOS[k][1]; z = a + CONCEPTOS[k][2] + (CONCEPTOS['skill'][2] if k == 'instrucciones' else 0)
    return f'<section class="b concepto" id="c-{k}"><p class="min">Concepto. Minutos {a} a {z}</p><h2>{t}</h2>{x}{y}</section>'
for antes, k in (('r1', 'tokens'), ('r2', 'contexto'), ('pausa', 'costes'), ('r5', 'instrucciones'), ('r6', 'agente'), ('cierre', 'palabras')):
    m = re.search(rf'<section class="b [a-z]*" id="{antes}">', cuerpo)[0]; quita(m, concepto(k) + m)
ESTILO = '<style>.concepto{border-left:clamp(8px,1.2vw,18px) solid #17324d}.concepto .min{color:#17324d}.palabras{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:0}.palabras div{display:block;border:2px solid var(--linea);border-radius:8px;padding:14px 18px}.palabras dt{font:700 21px/1.3 "Bricolage Grotesque",sans-serif}.palabras dd{margin:4px 0 0}.cuenta{margin-top:24px}.cuenta label{display:block;margin-bottom:8px}.cuenta textarea{width:100%;box-sizing:border-box;font:18px/1.5 "Atkinson Hyperlegible",Verdana,sans-serif;padding:12px 14px;border:2px solid var(--tinta);border-radius:6px;background:#fff;color:var(--tinta)}.barra{height:18px;border-radius:9px;background:var(--suave);border:1px solid var(--linea);overflow:hidden;margin-bottom:12px}.barra i{display:block;height:100%;width:0;background:#17324d}@media(max-width:640px){.palabras{grid-template-columns:1fr}}</style>'
quita('<header class="b" id="arranque">', ESTILO + '<header class="b" id="arranque">')
quita('Y os lleváis los textos para usarlos en casa.', 'Por el camino vais a entender las palabras que salen en todas partes: modelo, token, contexto, instrucciones, skill, API y agente.')
quita('Los retos van en amarillo.', 'Los retos van en amarillo y, después de casi todos, se explica un concepto.')
quita('<a href="#x1">Extras</a>', '<a href="#c-palabras">Las palabras</a><a href="#x1">Extras</a>')
quita('<h3>Clasifica los gastos y compara los años</h3>', '<h3>En casa: clasifica los gastos y compara los años</h3>')
quita('<h3>Comprueba una cuenta</h3>', '<h3>En casa: comprueba una cuenta</h3>')
quita('¿Hay alguna que os sorprenda?</p>', '¿Hay alguna que os sorprenda? Con la calculadora: ¿cuánto cuesta en un año?</p>')
quita('<h3>Primero, un chat normal</h3>', '<h3>En casa: prueba antes con un chat normal</h3>')
quita('La próxima vez, la pegas al principio y no empiezas de cero.</p>', 'La próxima vez, la pegas al principio y no empiezas de cero. Si le pones un nombre y un «cuándo se usa», ya es una skill.</p>')
quita('esta página se revisó el 29 de diciembre', 'esta página se revisó el 30 de diciembre')
JS_TK = "(function(){var t=document.getElementById('tk'),n=document.getElementById('tk-n'),b=document.getElementById('tk-b');function f(){var c=t.value.length,k=Math.ceil(c/4),p=k/27000*100;n.textContent=c.toLocaleString('es-ES')+' caracteres: unos '+k.toLocaleString('es-ES')+(k===1?' token':' tokens')+'. '+(p>100?'No caben en el contexto de ChatGPT gratis en modo rápido.':'Ocupan '+(p<0.1&&k?'menos del 0,1':p.toLocaleString('es-ES',{maximumFractionDigits:1}))+' % del contexto de ChatGPT gratis en modo rápido.');b.style.width=Math.min(100,p)+'%'}t.addEventListener('input',f);f()})();"
casos = json.dumps([{k: c[k] for k in ('id', 'prepara', 'n3', 'ejemplo')} for c in CASOS], ensure_ascii=False)
ZIP = 'data:application/zip;base64,' + base64.b64encode((RAIZ / 'datos' / 'carpeta-desordenada.zip').read_bytes()).decode()
enlaza = lambda x: x.replace('href="datos/carpeta-desordenada.zip" download', f'href="{ZIP}" download="carpeta-desordenada.zip"')
(RAIZ / 'index.html').write_text(pagina('IA mix: seis retos para todos', 'Taller práctico de IA por videollamada para adultos y adolescentes juntos.', enlaza(cuerpo), f'window.CASOS = {casos}; const MOLDE6 = {json.dumps(R6A, ensure_ascii=False)}; {JS_TK}'), encoding='utf-8')

# ---------- Hoja de ensayo ----------
from ensayo import KAHOOT, CREAR, JUGAR, TABLAK, ENSAYO, BOTONES, ORDEN, ANTES, VIDEO, TARDE, TITULOS, MIS_K, lanza, BTN_K, TIT_K, CREAR_PDF
R = banco.R
SOLO_MIX = {  # el mix recorta estas partes; los demás cursos usan ENSAYO tal cual
 'r3': dict(min=12, casa=(1, 2), decir=[('Haz la suma de Mercasol en directo. Si la IA falla, mejor ejemplo imposible.', 'Multiplica en directo lo que cuesta Videomar pagado dos veces: 13,99 × 2 × 12 = 335,76 €. Clasificar y sumar Mercasol queda para casa.')]),
 'r5': dict(casa=(1,), decir=[('Enseña primero el chat normal. Después lanza el agente: así se ve la diferencia.', 'La prueba con el chat normal queda para casa: no da tiempo.'), ('Al acabar, abre el Excel', 'Mientras trabaja, explica qué es un agente con la diapositiva 21.</li><li>Al acabar, abre el Excel')])}
def conc(k):
    d, a, n, t, notas = CONCEPTOS[k]; m = minutos(d)[0] + a
    return f'<section class="b concepto" id="c-{k}"><p class="min">Concepto. Minutos {m} a {m + n}. Diapositiva {DIAPO[k]}</p><h2>{t}</h2><h3>Qué decir</h3><ul>{"".join(f"<li>{x}</li>" for x in notas)}</ul></section>'
def reto(i, titulo, e):
    s = SOLO_MIX.get(i, {}); e = dict(e, min=s.get('min', e['min']), hazlo=[(('Extra, para casa: ' + t[0].lower() + t[1:]) if n in s.get('casa', ()) else t, x, y) for n, (t, x, y) in enumerate(e['hazlo'])])
    for a, b in s.get('decir', ()): assert a in e['decir'], a; e['decir'] = e['decir'].replace(a, b)
    return reto_(i, titulo, e) + ''.join(conc(k) for k, c in CONCEPTOS.items() if c[0] == i)
def reto_(i, titulo, e):
    hazlo = pasos(*[(t, (f'<p>{n}</p>' if n else '') + (copia(x, 'largo') if x else '')) for t, n, x in e['hazlo']])
    return sec(i, titulo, f'<label class="hecho"><input type="checkbox" id="ok-{i}">Ensayado</label><h3>Hazlo tú ahora ({e["min"]} minutos)</h3>{hazlo}<div class="sale"><h3>Qué debería salirte</h3>{e["sale"]}</div><h3>Qué compartes en pantalla</h3><div style="margin-bottom:1em">{e["comparte"]}</div><h3>Cómo enseñarlo en clase</h3>{e["decir"]}<h3>Si algo falla</h3>{e["falla"]}', '')
def _d(n, k, por):
    a = minutos(CONCEPTOS[k][0])[0] + CONCEPTOS[k][1]; return (f'<a href="#c-{k}"><b>{n}</b></a>', f'{a} a {a + CONCEPTOS[k][2]}', DIAPO[k], por)
DONDE = [('<a href="#inicio"><b>Modelos y aplicaciones</b></a>', '{} a {}'.format(minutos('quien')[0], minutos('quien')[0] + 7), DIAPO['modelos'], 'El juego de los nombres'), _d('Tokens', 'tokens', 'Terminar una frase entre todos'), _d('Contexto y chats muy largos', 'contexto', 'Reto 1: el mismo encargo, con y sin datos'), _d('Costes: gratis, suscripción y API', 'costes', 'Reto 3: cuánto cuesta la pregunta del banco'), _d('Prompt, instrucciones y skill', 'instrucciones', 'Reto 4: el texto largo del análisis'), _d('Una skill por dentro', 'skill', 'Reto 4: ese texto, convertido en skill'), _d('Agente', 'agente', 'Reto 5: se explica mientras trabaja'), ('<b>Repaso de las ocho palabras</b>', '{} a {}'.format(minutos('cierre')[0], minutos('cierre')[0] + 1), DIAPO['palabras'], 'El cierre')]
cuerpo = f'''{ESTILO}<header class="b suave"><h1>Hoja de ensayo</h1><p>Para quien da la clase. Haz los seis retos en tu ordenador, uno detrás de otro, y marca los que ya tienes. Contiene las soluciones: <b>no la compartas en la videollamada</b>. Ábrela en otra pantalla, en el móvil o impresa.</p>
<p><b>Cuánto se tarda:</b> los seis retos suman unos {sum(SOLO_MIX.get(k, {}).get("min", e["min"]) for k, e in ENSAYO.items() if k[0] == "r")} minutos, según la estimación de cada uno.</p><div class="fila"><a class="btn" href="#r1">Empezar el ensayo</a><a class="btn claro" href="{MIS_K}" target="_blank" rel="noopener">Mis kahoots</a>{BOTONES.replace(chr(34)+"btn"+chr(34), chr(34)+"btn claro"+chr(34))}<a class="btn claro" href="index.html">Página de los alumnos</a><a class="btn claro" href="../guia.html">Guía de los cursos</a></div></header>
<nav aria-label="Secciones"><a href="#orden">Resumen</a><a href="#conceptos">Conceptos</a><a href="#kahoot">Kahoot</a><a href="#antes">Antes</a><a href="#video">Videollamada</a><a href="#charla">Charla</a><a href="#inicio">Inicio</a>{"".join(f'<a href="#{k}">{t.split(":")[0]}</a>' for k, t in TITULOS.items() if k[0] == "r")}<a href="#x1">Extras</a><a href="#horario">Horario</a></nav><main>
<section class="b" id="orden"><h2>Qué abrir y quién hace qué</h2>{ORDEN}</section><section class="b concepto" id="conceptos"><h2>Los conceptos y dónde están</h2><p>Cada uno se explica justo después de verlo en un reto. En la presentación llevan una franja azul a la izquierda.</p>{tabla(["Concepto", "Minutos", "Diapositiva", "Se engancha a"], DONDE)}<p><b>Lo que se ha recortado para que quepan:</b> clasificar los gastos y sumar Mercasol (reto 3) y la prueba con el chat normal (reto 5) pasan a casa. El reto 6 baja de 15 a 10 minutos.</p></section><section class="b suave" id="kahoot"><h2>Los tres kahoots</h2>{KAHOOT}</section><section class="b" id="antes"><h2>Antes de la clase</h2>{ANTES}</section><section class="b suave" id="video"><h2>Cómo darlo por videollamada</h2>{VIDEO}</section>
<section class="b" id="charla"><p class="min">Minutos 0 a 4</p><h2>Para abrir la charla</h2><p>Con la diapositiva 1 en pantalla, antes del kahoot 1. Son tus notas, para leer de un vistazo.</p>{"".join(f"<h3>{t}</h3><ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>" for t, xs in CHARLA)}
<div class="ojo"><p><b>Si te preguntan por los 20 €:</b> ChatGPT Plus y Claude Pro cuestan 20 dólares al mes; en España, con IVA, algo más. Claude Pro no incluye Fable 5.2: se paga aparte. Claude es solo para mayores de 18. Para los retos de hoy basta una cuenta gratuita.</p></div><p><b>Si vas tarde:</b> {TARDE["arranque"]}.</p></section>
<section class="b suave" id="inicio"><h2>El inicio: posibilidades y modelos</h2><p>Son 14 minutos, del 4 al 18, más 3 de tokens, y no necesitas la IA. Va en las diapositivas 3 a 6. Se juega con el <a href="#kahoot">kahoot 1</a>. Si falla, muestra las diapositivas de reserva 27 y 28, que están ocultas al final.</p>{lanza("1-inicio", "Al acabar la bienvenida")}
{tabla(["Frase", "Respuesta"], [(t, r) for t, _, r in PUEDE])}{modelos}<p>Si te preguntan cuál es la mejor: cambia cada pocas semanas y depende de la tarea. Para lo de hoy, cualquiera gratuita sirve.</p>
<p class="nota">Sobre Luna: la ayuda de OpenAI llama GPT-5.6 Luna al modelo gratuito del chat, y GPT-6 Luna al de Codex. Por eso en clase se dice solo «Luna».</p></section>
''' + conc('tokens') + ''.join(reto(k, t, ENSAYO[k]) for k, t in TITULOS.items()) + \
f'<section class="b suave" id="horario"><h2>Horario y qué recortar</h2>{tabla(["Minutos", "Qué toca", "Si vas tarde"], [("{} a {}".format(*minutos(k)), t, TARDE[k]) for _, t, k in PLAN])}<p>Sobran 6 minutos hasta las dos horas. Son tu margen, y el kahoot final usa 5: si llegas al minuto 107 con retraso, quítalo.</p></section></main>'
(RAIZ / 'ensayo.html').write_text(pagina('Hoja de ensayo: IA mix', 'Guía para quien da la clase.', enlaza(cuerpo)), encoding='utf-8')

# ---------- Todos los kahoots, para quien da la clase ----------
from kahoot import KAHOOTS, OTROS_K
TK = {n: (ti, ps) for n, ti, ps in KAHOOTS + OTROS_K}
USO = [('IA mix', [('1-inicio', 'Al empezar'), ('2-timos', 'Reto 2'), ('3-final', 'Al acabar, si hay tiempo')]),
 ('Adultos y adolescentes, sesión 1', [('1-inicio', 'En «Las IA de hoy», los 8 minutos opcionales del principio'), ('4-dia-a-dia', 'Al acabar: 5 minutos más')]),
 ('Adultos, sesión 2', [('2-timos', 'Al empezar'), ('3-final', 'Al acabar: 5 minutos más')]), ('Adolescentes, sesión 2', [('2-timos', 'Al empezar'), ('5-paga-y-agente', 'Al acabar: 5 minutos más')]),
 ('IA Essentials, sesión 1', [('6-essentials-1', 'Al acabar: 5 minutos más')]), ('IA Essentials, sesión 2', [('7-essentials-2', 'Al acabar: 4 minutos más')])]
baja_k = lambda n, r='': f'<a href="{r}mix/kahoot/{n}.pdf" download>PDF</a> · <a href="{r}mix/kahoot/{n}.xlsx" download>Excel</a>'
cuerpo = f'''<header class="b suave"><h1>Los kahoots de los cursos</h1><p>Para quien da la clase. Contiene las respuestas: no la compartas en pantalla.</p><div class="fila">{BTN_K}<a class="btn claro" href="guia.html">Guía de los cursos</a></div></header><main>
<section class="b"><h2>Qué kahoot va en cada sesión</h2>{tabla(["Curso", "Kahoot", "Cuándo", "Archivos", "¿Lo tienes?"], [(f"<b>{c}</b>" if not i else "", TK[n][0], cu, baja_k(n), f"Sí: «{TIT_K[n]}»" if n in TIT_K else "Hay que crearlo") for c, ks in USO for i, (n, cu) in enumerate(ks)])}<p>Los tres del mix ya están en tu carpeta y valen también para otros cursos. <b>Faltan cuatro:</b> el repaso del día a día, la final de adolescentes y los dos de IA Essentials.</p><div class="ojo"><p><b>Con la cuenta personal gratuita solo entran 10 jugadores.</b> Si sois más, que algunos compartan móvil, o vota a mano alzada.</p></div></section>
<section class="b suave"><div class="dos"><div><h3>Para crear los que faltan</h3>{CREAR_PDF}</div><div><h3>En clase</h3>{JUGAR}<p><b>Si Kahoot falla, no lo arregles en directo:</b> lee las preguntas de abajo y vota a mano alzada.</p></div></div></section>
<section class="b"><h2>Preguntas y respuestas</h2>{"".join(f"<details><summary>{ti} ({len(ps)} preguntas)</summary>{TABLAK(ps)}</details>" for ti, ps in TK.values())}</section></main>'''
(RAIZ.parent / 'kahoots.html').write_text(pagina('Los kahoots de los cursos', 'Para quien da la clase.', cuerpo).replace('href="../img/', 'href="img/'), encoding='utf-8')
print('hecho')
if __name__ == '__main__': import version; version.sellar()
