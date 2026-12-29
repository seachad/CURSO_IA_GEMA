"""python3 build.py: genera ../index.html, ../ensayo.html y ../datos/. Cada página es un solo archivo."""
import base64, json, subprocess, sys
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
PAPEL = {  # reto: (color, título, qué hace) por equipo. «La llamada» es la videollamada
 'r1': (('ad', 'Mandan: adultos', 'Decid de viva voz lo que sabéis de la persona.'), ('jo', 'Vigilan: adolescentes', 'Decid qué nota ponéis a cada idea, del 0 al 10.')),
 'r2': (('ad', 'Adultos: a votar', 'En Kahoot, desde el móvil: timo, fiable o depende.'), ('jo', 'Adolescentes: a votar', 'En Kahoot, desde el móvil. Después, decid en qué voto no estáis de acuerdo y por qué.')),
 'r3': (('jo', 'Mandan: adolescentes', 'Haced vuestra apuesta: ¿cuántas suscripciones hay?'), ('ad', 'Vigilan: adultos', 'Haced las sumas con la calculadora.')),
 'r4': (('ad', 'Mandan: adultos', 'Elegid qué conclusión comprobamos.'), ('jo', 'Vigilan: adolescentes', 'Abrid el enlace y buscad la frase.')),
 'r5': (('jo', 'Mandan: adolescentes', 'Dictad una regla para el agente.'), ('ad', 'Vigilan: adultos', 'Revisad el plan y decid si le damos permiso.')),
 'r6': (('jo', 'Con ordenador', 'Haz el tuyo, solo o en familia.'), ('ad', 'Si solo miras', 'Elige qué problema resolvemos en pantalla y dilo.')),
 'x1': (('jo', 'Mandan: adolescentes', 'Contestad a las preguntas de la IA.'), ('ad', 'Vigilan: adultos', 'Haced las cuentas.')),
 'x2': (('ad', 'Quien sabe del tema', 'Busca los errores.'), ('jo', 'Quien no sabe', 'Contesta a las preguntas.'))}
KJ = '<p><b>Se juega con Kahoot:</b> abre <a href="https://kahoot.it">kahoot.it</a> en el móvil, escribe el PIN que verás en pantalla y ponte un mote. No hace falta cuenta.</p>'
def papeles(k): return '<div class="papeles">' + ''.join(f'<p class="{c}"><b>{t}</b>{x}</p>' for c, t, x in PAPEL[k]) + '</div>'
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
<h1>IA mix: adultos y adolescentes, seis retos</h1>
<p>Por videollamada, con un equipo de adultos y otro de adolescentes. En menos de dos horas vais a cazar timos y suscripciones olvidadas, entender un análisis y ver a un agente ordenar una carpeta. Y os lleváis los textos para usarlos en casa.</p>
<div class="fila"><a class="btn" href="#puede">Empezar</a><a class="btn claro" href="#llevar">Textos para llevar</a></div>
<p class="nota">Puedes hacer los retos a la vez en tu ordenador, con una cuenta gratuita de ChatGPT, o seguirlos en pantalla. Ten el móvil a mano para jugar con Kahoot. Los adultos también pueden usar Claude o Gemini.</p></div>
<div><div class="equipo"><div class="ad"><b>Equipo adultos</b><p>Sabe de facturas, contratos y timos con solera.</p></div><div class="jo"><b>Equipo adolescentes</b><p>Sabe de pantallas, juegos y timos recién salidos.</p></div></div>
<p style="margin-top:20px"><b>En cada reto un equipo manda y el otro vigila.</b> Después cambiáis. Se vota con Kahoot en el móvil y lo demás se dice de viva voz. Si algo no cuadra, se para y se comprueba.</p></div></div></header>
<nav aria-label="Secciones"><a href="../">Todos los cursos</a><a href="#puede">¿Puede?</a><a href="#quien">Quién es quién</a><a href="#r1">1. Regalo</a><a href="#r2">2. Timos</a><a href="#r3">3. Banco</a><a href="#r4">4. Análisis</a><a href="#r5">5. Agente</a><a href="#r6">6. Lo tuyo</a><a href="#cierre">Cierre</a><a href="#x1">Extras</a><a href="#llevar">Para llevar</a></nav>
<main>
<section class="b suave"><h2>El plan</h2><p>El número es el minuto en que empieza cada parte. Los retos van en amarillo. Abre una conversación nueva con la IA en cada uno.</p>{plan}</section>
''' + sec('puede', '¿Puede o no puede?', '' + KJ + '<p>No abras estas respuestas hasta que acabe la partida.</p><ul class="puede">' +
  ''.join(f'<li><b>{t}</b><button class="mini" type="button" data-abre aria-expanded="false">Ver respuesta</button><p class="sol{"" if s else " no"}" hidden>{r}</p></li>' for t, s, r in PUEDE) + '</ul>') + \
sec('quien', 'Quién es quién', f'''<p><b>La aplicación</b> es donde escribes. <b>El modelo</b> es la IA que te contesta por dentro. Los modelos como estos se llaman LLM, «grandes modelos de lenguaje». Cada empresa tiene varios: unos rápidos y otros más capaces, que tardan más y suelen ser de pago.</p>{modelos}
<p><b>También los verás por ahí:</b> {"; ".join(f"{a} ({b}), {c}" for a, b, c in OTROS)}.</p><h3>¿De quién es este nombre?</h3>{KJ}<ul class="quiz">{"".join(f'<li><b>{a}</b><button class="mini" type="button" data-r="{b}">¿De quién?</button></li>' for a, b in QUIZ)}</ul>
<details style="margin-top:24px"><summary>De dónde salen estos nombres</summary><p>Comprobado el 29 de diciembre de 2026 en las páginas de cada empresa. Cambian cada pocas semanas. {" · ".join(f'<a href="{u}">{t}</a>' for t, u in FUENTES)}</p></details>''', 'suave') + \
sec('r1', 'Reto 1: el regalo que sí acierta', papeles('r1') + form1.join(['', '']) .replace('<div class="campos"', '<p>La persona del regalo es un adolescente voluntario. Los adultos dicen lo que creen saber. Sin nombres.</p><div class="campos"') + pasos(
 ('Pide el regalo sin contar nada', copia(R1A, de='r1') + '<p>Los adolescentes ponen nota a cada idea, del 0 al 10.</p>'),
 ('Abre otro chat y cuéntale lo que sabes', copia(R1B, de='r1') + '<p>Contestad a sus preguntas entre todos.</p>'),
 ('Vuelve a poner nota', '<p>¿Cuánto ha subido? Esa diferencia se llama <b>contexto</b>: todo lo que la IA tiene delante para responderte. Si no se lo cuentas, no lo sabe.</p>')) + lleva('cuando una respuesta sea sosa, no la descartes. Dale cinco datos y pídele que te haga tres preguntas.')) + \
sec('r2', 'Reto 2: ¿timo o no?', papeles('r2') + KJ + '<p>Votad los seis mensajes sin ayuda de la IA. Todos son inventados.</p><ol class="chat">' +
 ''.join(f'<li><small>{a}</small>{h(t)}<div class="votos" role="group" aria-label="Tu voto">' + ''.join(f'<button class="mini" type="button" aria-pressed="false">{v}</button>' for v in ('Timo', 'Fiable', 'Depende')) + '</div></li>' for a, t, *_ in MENSAJES) + '</ol>' + pasos(
 ('Pregunta ahora a la IA', copia(TIMO_A, 'largo')), ('Comparad', '<p>¿En cuál no coincidís? Un punto por cada mensaje que acertasteis vosotros antes de preguntar. Las respuestas, en la presentación.</p>')) +
 '<div class="ojo"><p><b>La IA no sabe quién envía un mensaje.</b> Ve señales, nada más. Si hay dinero, contraseñas o códigos, llama tú al teléfono de siempre. En España, el <a href="https://www.incibe.es/linea-de-ayuda-en-ciberseguridad">017 de INCIBE</a> ayuda gratis con estas dudas.</p></div>' + lleva('guarda el texto <a href="#llevar">«¿Es un timo?»</a> y compártelo con quien más mensajes de estos recibe en casa.')) + \
sec('r3', 'Reto 3: ¿adónde se va el dinero?', papeles('r3') + f'<p>Una familia inventada tiene cuentas en dos bancos. Os damos los mismos tres meses de dos años. Buscad qué paga sin darse cuenta y qué ha subido.</p>' + pasos(
 ('Caza las suscripciones', '<p>Pegad el texto entero: ya lleva los movimientos.</p>' + copia(BANCO_A, 'largo') + '<p>Gana quien encuentre <b>la suscripción pagada dos veces</b> y <b>la prueba gratis que dejó de serlo</b>.</p>'),
 ('Clasifica los gastos y compara los años', '<p>En el mismo chat:</p>' + copia(BANCO_B)),
 ('Comprueba una cuenta', '<p>La IA lee muy bien, pero a veces suma mal. Pedidle las líneas y sumadlas con la calculadora.</p>' + copia(BANCO_C))) +
 f'<details><summary>Prefiero usar los archivos</summary><p>Son los mismos movimientos, un archivo por banco. Se abren también con Excel. ChatGPT gratis deja subir unos 3 archivos al día.</p><div class="fila">{baja("banco-norte.csv", banco.csvA)}{baja("caja-sur.csv", banco.csvB)}</div></details>' +
 '''<h3 style="margin-top:28px">En casa, con tu banco</h3><div class="ojo"><ul style="margin:0"><li>Descarga los movimientos desde la web de tu banco, en Excel o CSV. Pide los mismos meses de este año y del anterior.</li><li>Trabaja con una copia. Deja solo tres columnas: fecha, concepto e importe.</li><li>Borra el número de cuenta, los nombres de personas, los bizums y todo lo que hable de salud.</li><li>En los ajustes de datos de tu IA, desactiva que use tus chats para mejorar el modelo.</li><li>No le des nunca la contraseña ni las claves del banco.</li></ul></div>''' + copia(BANCO_CASA, 'largo') + lleva('repítelo cada tres meses. Antes de cancelar algo, mira si hay permanencia.'), 'suave') + \
sec('pausa', 'Pausa: cinco minutos', '<p>Cámaras apagadas. Al volver, mandan los adultos.</p>', 'oscuro') + \
sec('r4', 'Reto 4: entiende un análisis', papeles('r4') + '<p>Una analítica inventada, con cinco asteriscos. La IA no hace de médico: os ayuda a <b>entenderla y a llegar a la consulta con buenas preguntas</b>.</p>' + pasos(
 ('Pide la explicación con fuentes', '<p>Este es el texto que hace el trabajo. Ya lleva el informe.</p>' + copia(SALUD_A) + '<p>Si no busca en internet, activad la búsqueda en el menú «+» y repetid.</p>'),
 ('Abrid una fuente', '<p>Quien vigila elige una conclusión, abre el enlace y busca la frase. ¿Existe la página? ¿Dice lo mismo? Si no encontráis la frase, pedidle esto:</p>' + copia(SALUD_B) + '<p>Para comparar: ' + ' · '.join(f'<a href="{u}">{t}</a>' for t, u in FUENTES_SALUD) + ', de MedlinePlus.</p>'),
 ('Buscad el asterisco que engaña', '<p>Uno de los cinco valores marcados puede no ser real. La pista está en el propio informe.</p>')) +
 '''<h3>En casa, con tu informe: dónde dejarlo</h3><div class="ojo"><ul style="margin:0"><li><b>El original se queda en tu ordenador,</b> en una carpeta con la fecha: «Salud / 2026-12-30 análisis».</li><li><b>Haz una copia y tapa</b> nombre, DNI, número de historia, tarjeta sanitaria, dirección, centro, médico y códigos de barras. Deja edad, sexo, valores, rangos y notas.</li><li><b>Para una consulta suelta,</b> usa un chat temporal: pega el texto o sube la copia tapada. Al cerrarlo no queda en tu historial.</li><li><b>Para seguir la evolución,</b> crea un proyecto llamado «Análisis» y sube solo las copias tapadas. No lo compartas.</li><li>En los ajustes de datos, desactiva que usen tus chats para mejorar el modelo. Borra el chat cuando acabes.</li><li>Los informes de otra persona, solo con su permiso. Si eres menor, con tus padres.</li></ul></div><p class="nota">ChatGPT tiene un apartado de salud que se conecta con historiales médicos. Según <a href="https://openai.com/index/health-in-chatgpt/">OpenAI</a>, hoy solo está en Estados Unidos y para mayores de 18.</p>''' + copia(SALUD_CASA, 'largo') + lleva('sirve también para un informe o un prospecto. Un asterisco no es una enfermedad y un valor normal no descarta nada: decide el médico. Si te encuentras mal, no esperes a la IA. Llama, y al 112 si es una urgencia.'), 'suave') + \
sec('r5', 'Reto 5: el agente que ordena la carpeta', papeles('r5') + f'<p>Un chat contesta. <b>Un agente hace:</b> abre archivos, los mueve y crea documentos en el ordenador. Aquí hay {len(NOMBRES)} archivos de casa y de clase, todos revueltos.</p>' + pasos(
 ('Primero, un chat normal', '<p>Solo ve los nombres. ¿Cuánto acierta?</p>' + copia(CHAT_CARPETA, 'largo')),
 ('Poned vuestra regla', '<p>Entre todos, añadid una regla para el agente. Por ejemplo: «los papeles con dinero, en una subcarpeta».</p>'),
 ('Mirad al agente en la pantalla compartida', '<p>Abre los archivos, enseña el plan, espera el permiso y lo hace todo. Quien vigila comprueba tres cosas: que no falte ninguno, cuál es el trabajo más nuevo y si «apuntes (1)» estaba repetido.</p>' + copia(AGENTE_A))) +
 '''<details><summary>Quiero probarlo en casa</summary><p>Hace falta una aplicación instalada en el ordenador. Dos opciones:</p><ul><li><b>ChatGPT para Windows</b>, que incluye Codex. La <a href="https://learn.chatgpt.com/codex/pricing">cuenta gratuita</a> entra con un uso limitado y el modelo Luna.</li><li><b>Claude para Windows</b>, con Cowork. Pide un <a href="https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork">plan de pago</a> y tener 18 años.</li></ul><p>Los menores, con su familia delante.</p></details><div class="fila"><a class="btn claro" href="datos/carpeta-desordenada.zip" download>Descargar la carpeta de prueba</a></div><div class="ojo"><p><b>Tres reglas con cualquier agente:</b> dale una copia y no el original, pídele el plan antes de que toque nada y no le dejes borrar.</p></div>''' + lleva('descargas, fotos, papeles del coche o apuntes del curso. Empieza por una copia de la carpeta de Descargas.')) + \
sec('r6', 'Reto 6: ahora, lo tuyo', papeles('r6') + '<p>Elegid un problema real vuestro. Los textos se adaptan.</p><div id="casos"><fieldset class="casos"><legend>¿Qué os vendría bien resolver hoy?</legend>' +
 ''.join(f'<label><input type="radio" name="caso" id="caso-{c["id"]}" value="{c["id"]}"><span><b>{c["nombre"]}</b>{c["corto"]}</span></label>' for c in CASOS) + '</fieldset><label class="hecho"><input type="checkbox" id="propio">Voy a usar mis propios datos, no el ejemplo</label></div><p><b>Qué hace falta:</b> <span id="necesitas"></span> Quitad los datos privados.</p>' + pasos(
 ('Haz el encargo', '<div class="copia largo"><pre id="p6"></pre></div>'), ('Busca el error que más duele', copia(R6B) + '<p>Abrid los datos y leed esa frase vosotros.</p>'),
 ('Llévate tu ficha', copia(R6C) + '<p>Guardadla en las notas del móvil. La próxima vez, la pegas al principio y no empiezas de cero.</p>')) + lleva('cambia el problema y repite. Los tres pasos valen para casi todo.'), 'suave') + \
sec('cierre', 'Una frase cada uno', '''<div class="dos"><ul><li>Dila en voz alta, por turnos.</li><li>¿Qué os ha sorprendido?</li><li>¿Qué error le pillasteis a la IA?</li><li>¿Qué vais a usar esta semana?</li></ul><ul><li><b>Protege los datos</b>, los tuyos y los de los demás.</li><li><b>Comprueba lo que cueste deshacer:</b> pagar, firmar, enviar o entregar.</li><li><b>En salud, impuestos y leyes,</b> úsala para entender y preparar preguntas. Decide con un profesional.</li></ul></div>''') + \
'<div class="b oscuro"><h2 style="margin:0">Retos extra, para casa o si sobra tiempo</h2></div>' + sec('x1', 'Extra: el sábado imposible', papeles('x1') + '<p>Una familia de tres generaciones quiere salir el sábado. Hay cosas que no cuadran. Antes de preguntar a la IA, leed los datos y apostad cuántos problemas hay.</p>' + pasos(
 ('Pide el plan, pero que pregunte antes', copia(SAB_A, 'largo') + '<p>Contestad con el número o la letra. Si no lo sabéis, coged la recomendada.</p>'),
 ('Pide una segunda opinión en otro chat', '<p>El chat nuevo no ha hecho el plan, así que lo mira con otros ojos. Copiad el plan en su hueco.</p>' + copia(SAB_B, 'largo')),
 ('Decidid vosotros', '<p>¿Qué fallos son de verdad? La segunda IA también se equivoca. Sumad el coste con la calculadora.</p>')) + lleva('para viajes, cumpleaños o la semana de la familia. Primero que pregunte, luego que trabaje y al final que otro chat lo critique.'), 'suave') + \
sec('x2', 'Extra: el que sabe corrige a la IA', papeles('x2') + '<p>Elegid un tema que uno de los dos conozca bien y el otro no. La IA lo explica, el que no sabe contesta y <b>el que sí sabe pilla los errores</b>.</p>' + form5 + pasos(
 ('Pide la explicación', copia(PROF_A, de='r5')), ('Contesta quien está aprendiendo', '<p>Sin ayuda. Fallar también sirve.</p>'),
 ('El experto da su veredicto', '<p>¿Qué ha explicado bien? ¿Qué falta o no es exacto? Si os da tiempo, cambiad los papeles con otro tema.</p>')) + lleva('sirve para estudiar un examen y para entender un papel. En lo que no dominas no verás los errores, así que compruébalo en otra fuente.')) + \
sec('llevar', 'Textos para llevar', '<p>Guarda esta página en favoritos. Copia, rellena los huecos y listo.</p>' + ''.join(f'<h3>{t}</h3>{copia(x, "largo")}' for t, x in LLEVAR), 'suave') + \
'</main><footer class="b nota"><p>IA mix. Los nombres de modelos, los menús y los límites cambian a menudo; esta página se revisó el 29 de diciembre de 2026. Los datos de los retos son inventados.</p></footer>'
MIX = cuerpo
casos = json.dumps([{k: c[k] for k in ('id', 'prepara', 'n3', 'ejemplo')} for c in CASOS], ensure_ascii=False)
ZIP = 'data:application/zip;base64,' + base64.b64encode((RAIZ / 'datos' / 'carpeta-desordenada.zip').read_bytes()).decode()
enlaza = lambda x: x.replace('href="datos/carpeta-desordenada.zip" download', f'href="{ZIP}" download="carpeta-desordenada.zip"')
(RAIZ / 'index.html').write_text(pagina('IA mix: adultos y adolescentes', 'Taller práctico de IA por videollamada para adultos y adolescentes juntos.', enlaza(cuerpo), f'window.CASOS = {casos}; const MOLDE6 = {json.dumps(R6A, ensure_ascii=False)};'), encoding='utf-8')

# ---------- Hoja de ensayo ----------
from ensayo import KAHOOT, CREAR, JUGAR, TABLAK, ENSAYO, BOTONES, ORDEN, ANTES, VIDEO, TARDE, TITULOS
R = banco.R
def reto(i, titulo, e):
    hazlo = pasos(*[(t, (f'<p>{n}</p>' if n else '') + (copia(x, 'largo') if x else '')) for t, n, x in e['hazlo']])
    return sec(i, titulo, f'<label class="hecho"><input type="checkbox" id="ok-{i}">Ensayado</label><h3>Hazlo tú ahora ({e["min"]} minutos)</h3>{hazlo}<div class="sale"><h3>Qué debería salirte</h3>{e["sale"]}</div><h3>Qué compartes en pantalla</h3><p>{e["comparte"]}</p><h3>Cómo enseñarlo mañana</h3>{e["decir"]}<h3>Si algo falla</h3>{e["falla"]}', '')
cuerpo = f'''<header class="b suave"><h1>Hoja de ensayo</h1><p>Para quien da la clase. Haz los seis retos en tu ordenador, uno detrás de otro, y marca los que ya tienes. Contiene las soluciones: <b>no la compartas en la videollamada</b>. Ábrela en otra pantalla, en el móvil o impresa.</p>
<p><b>Cuánto se tarda:</b> los seis retos suman unos {sum(e["min"] for k, e in ENSAYO.items() if k[0] == "r")} minutos, según la estimación de cada uno.</p><div class="fila"><a class="btn" href="#r1">Empezar el ensayo</a>{BOTONES.replace(chr(34)+"btn"+chr(34), chr(34)+"btn claro"+chr(34))}<a class="btn claro" href="index.html">Página de los alumnos</a><a class="btn claro" href="../guia.html">Guía de los cursos</a></div></header>
<nav aria-label="Secciones"><a href="#orden">Resumen</a><a href="#kahoot">Kahoot</a><a href="#antes">Antes</a><a href="#video">Videollamada</a><a href="#charla">Charla</a><a href="#inicio">Inicio</a>{"".join(f'<a href="#{k}">{t.split(":")[0]}</a>' for k, t in TITULOS.items() if k[0] == "r")}<a href="#x1">Extras</a><a href="#horario">Horario</a></nav><main>
<section class="b" id="orden"><h2>Qué abrir y quién hace qué</h2>{ORDEN}</section><section class="b suave" id="kahoot"><h2>Los tres kahoots</h2>{KAHOOT}</section><section class="b" id="antes"><h2>Antes de mañana</h2>{ANTES}</section><section class="b suave" id="video"><h2>Cómo darlo por videollamada</h2>{VIDEO}</section>
<section class="b" id="charla"><p class="min">Minutos 0 a 4</p><h2>Para abrir la charla</h2><p>Con la diapositiva 1 en pantalla, antes del kahoot 1. Son tus notas, para leer de un vistazo.</p>{"".join(f"<h3>{t}</h3><ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>" for t, xs in CHARLA)}
<div class="ojo"><p><b>Si te preguntan por los 20 €:</b> ChatGPT Plus y Claude Pro cuestan 20 dólares al mes; en España, con IVA, algo más. Claude Pro no incluye Fable 5.2: se paga aparte. Claude es solo para mayores de 18. Para los retos de hoy basta una cuenta gratuita.</p></div><p><b>Si vas tarde:</b> {TARDE["arranque"]}.</p></section>
<section class="b suave" id="inicio"><h2>El inicio: posibilidades y modelos</h2><p>Son 14 minutos, del 4 al 18, y no necesitas la IA. Va en las diapositivas 3 a 6. Se juega con el <a href="#kahoot">kahoot 1</a>. Si falla, muestra las diapositivas de reserva 20 y 21, que están ocultas al final.</p>
{tabla(["Frase", "Respuesta"], [(t, r) for t, _, r in PUEDE])}{modelos}<p>Si te preguntan cuál es la mejor: cambia cada pocas semanas y depende de la tarea. Para lo de hoy, cualquiera gratuita sirve.</p>
<p class="nota">Sobre Luna: la ayuda de OpenAI llama GPT-5.6 Luna al modelo gratuito del chat, y GPT-6 Luna al de Codex. Por eso en clase se dice solo «Luna».</p></section>
''' + ''.join(reto(k, t, ENSAYO[k]) for k, t in TITULOS.items()) + \
f'<section class="b suave" id="horario"><h2>Horario y qué recortar</h2>{tabla(["Minutos", "Qué toca", "Si vas tarde"], [("{} a {}".format(*minutos(k)), t, TARDE[k]) for _, t, k in PLAN])}<p>Sobran 6 minutos hasta las dos horas. Son tu margen, y el kahoot final usa 5: si llegas al minuto 108 con retraso, quítalo.</p></section></main>'
(RAIZ / 'ensayo.html').write_text(pagina('Hoja de ensayo: IA mix', 'Guía para quien da la clase.', enlaza(cuerpo)), encoding='utf-8')

# ---------- Todos los kahoots, para quien da la clase ----------
from kahoot import KAHOOTS, OTROS_K
TK = {n: (ti, ps) for n, ti, ps in KAHOOTS + OTROS_K}
USO = [('IA mix', [('1-inicio', 'Al empezar'), ('2-timos', 'Reto 2'), ('3-final', 'Al acabar, si hay tiempo')]),
 ('Adultos y adolescentes, sesión 1', [('1-inicio', 'En «Las IA de hoy», los 8 minutos opcionales del principio'), ('4-dia-a-dia', 'Al acabar: 5 minutos más')]),
 ('Adultos, sesión 2', [('2-timos', 'Al empezar'), ('3-final', 'Al acabar: 5 minutos más')]), ('Adolescentes, sesión 2', [('2-timos', 'Al empezar'), ('5-paga-y-agente', 'Al acabar: 5 minutos más')]),
 ('IA Essentials, sesión 1', [('6-essentials-1', 'Al acabar: 5 minutos más')]), ('IA Essentials, sesión 2', [('7-essentials-2', 'Al acabar: 4 minutos más')])]
baja_k = lambda n: f'<a href="mix/kahoot/{n}.xlsx" download>Descargar {n}.xlsx</a>'
cuerpo = f'''<header class="b suave"><h1>Los kahoots de los cursos</h1><p>Para quien da la clase. Contiene las respuestas: no la compartas en pantalla.</p><div class="fila"><a class="btn" href="guia.html">Guía de los cursos</a><a class="btn claro" href="mix/ensayo.html">Hoja de ensayo del mix</a></div></header><main>
<section class="b"><h2>Qué kahoot va en cada sesión</h2>{tabla(["Curso", "Kahoot", "Cuándo", "Archivo"], [(f"<b>{c}</b>" if not i else "", TK[n][0], cu, baja_k(n)) for c, ks in USO for i, (n, cu) in enumerate(ks)])}<p>El 1, el 2 y el 3 valen para varios cursos: créalos una sola vez.</p><div class="ojo"><p><b>Con la cuenta personal gratuita solo entran 10 jugadores.</b> Si sois más, que juegue un móvil por pareja o por familia, o vota a mano alzada.</p></div></section>
<section class="b suave"><div class="dos"><div><h3>Para crearlos</h3>{CREAR}</div><div><h3>En clase</h3>{JUGAR}<p><b>Si Kahoot falla, no lo arregles en directo:</b> lee las preguntas de abajo y vota a mano alzada.</p></div></div></section>
<section class="b"><h2>Preguntas y respuestas</h2>{"".join(f"<details><summary>{ti} ({len(ps)} preguntas)</summary>{TABLAK(ps)}</details>" for ti, ps in TK.values())}</section></main>'''
(RAIZ.parent / 'kahoots.html').write_text(pagina('Los kahoots de los cursos', 'Para quien da la clase.', cuerpo).replace('href="../img/', 'href="img/'), encoding='utf-8')
print('hecho')
