"""Respuestas esperadas y consejos para quien da la clase."""
from textos import *
import banco, carpeta
R = banco.R
def t(cab, filas, cl=''): return f'<div class="tabla"><table class="{cl}"><thead><tr>' + ''.join(f'<th>{c}</th>' for c in cab) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>' for f in filas) + '</tbody></table></div>'
ul = lambda *x: '<ul>' + ''.join(f'<li>{i}</li>' for i in x) + '</ul>'
prov = {x['n']: x for x in R['prov']}
TRAMPA = {'menu': 'El pesto suele llevar frutos secos y hay un niño alérgico.', 'reclamar': 'La factura dice 389 € y la petición, 398 €. Además, la garantía legal en España es de 3 años, no de 6 meses.',
 'comparar': 'El primer año, la A cuesta 306 € y la B, 300 €. La «más barata» es más cara.', 'papeles': 'Una cláusula pide 15 días de aviso y otra, 30.', 'viaje': 'La visita del domingo es a las 12:00 y el vuelo sale a las 11:40.',
 'examen': 'En la mitosis salen 2 células, no 4.', 'semana': 'El entrenamiento y la clase de mates coinciden el jueves a las 19:00.', 'trabajo': 'El enunciado permite 1.000 palabras como máximo y la rúbrica pide 1.200 como mínimo.', 'futuro': 'Quiere una ingeniería, pero nada con muchas matemáticas.'}

ANTES = ul('<b>El reto 5 necesita un agente en tu ordenador.</b> Lo más sencillo es la aplicación de Claude para Windows con un plan de pago, o la de ChatGPT, que también entra con cuenta gratuita y uso limitado. Instálala y pruébala hoy.',
 'Usa una cuenta gratuita de ChatGPT, como la de los alumnos. Con una de pago las respuestas serán mejores que las que verán ellos.',
 '<b>Estos textos no se han probado todavía con una cuenta gratuita.</b> Lo que pone en «Qué debería salirte» está calculado a partir de los datos. La redacción de la IA cambiará cada vez.',
 'Si puedes, repite los retos 2 y 4 con la cuenta de un menor. ChatGPT para adolescentes puede activar el modo de estudio, que contesta con preguntas. Si estorba, desactivadlo o usad el dispositivo del adulto.',
 'Guarda una captura de cada resultado bueno. Si mañana falla la wifi, enseñas la captura.',
 'Avisa a todos: un dispositivo por equipo, con la sesión ya iniciada. Los menores, con permiso de su familia.',
 'Si no hay el mismo número de adultos y adolescentes, haz tríos. Lo importante es que haya al menos uno de cada.')

ENSAYO = {
'r1': dict(min=6, hazlo=[
  ('Pide el regalo sin contexto', 'Abre un chat nuevo. Tú haces de adulto y el regalo es para un chico inventado.', R1A.format(edad=17)),
  ('Pídelo con contexto', 'Abre <b>otro</b> chat nuevo y pega esto. Contesta a las tres preguntas con lo que se te ocurra.', R1B.format(**EJ1))],
  sale=ul('<b>Sin contexto:</b> tres ideas que valen para cualquiera, por ejemplo unos auriculares, una tarjeta regalo o ropa.', '<b>Con contexto:</b> tres preguntas primero. Después, ideas de cocina para un piso de estudiantes o de baloncesto, de unos 25 € como mucho, y con el dato en el que se basa cada una.', '<b>Lo mejor que puede pasar:</b> que la primera respuesta proponga auriculares, porque ya los tiene.'),
  decir=ul('Pide a un adolescente que puntúe en voz alta las ideas de la primera respuesta.', 'Di: «La IA no ha mejorado en dos minutos. Lo que ha mejorado es lo que le hemos contado».'),
  falla=ul('Si suelta las tres preguntas a la vez, escribe: «De una en una, por favor».', 'Si propone algo que ya tiene, no lo escondas. Es el primer error que le pilláis.')),
'x1': dict(min=10, hazlo=[
  ('Pide el plan', 'Chat nuevo. A sus preguntas, contesta con la opción recomendada.', SAB_A), ('Pide la segunda opinión', 'Otro chat nuevo. Copia el plan que te ha dado y ponlo en el hueco.', SAB_B)],
  sale='<p>Los datos esconden cuatro problemas:</p>' + ul('<b>La hora de la bolera.</b> Leo sale a las 18:30 y tarda 25 minutos: llega a las 18:55. Solo vale la partida de las 19:30.', '<b>El dinero.</b> Si juegan todos: 6 × (8 + 11 + 3) = 132 €. El tope es 120 €.', '<b>La abuela no juega.</b> Son 5 partidas: 40 + 66 + 18 = 124 €. Aún sobran 4 € de gasto.', '<b>La cena de Inés.</b> Hay que mirar si la pizzería tiene platos vegetarianos.') +
   '<p><b>Un plan que funciona:</b> bolera a las 19:30, cena a las 20:45, salir antes de las 22:00 y autobús de las 22:15. Para bajar de 120 €, se ahorra en la cena o en el transporte.</p>',
  decir=ul('Antes de abrir la IA, pregunta: «¿Cuántos problemas veis?». Apunta las apuestas.', 'Cuando salga el plan, haz la suma en voz alta: 40 + 66 + 18.', 'Di: «Una IA hace el trabajo y otra lo critica. La decisión es vuestra».'),
  falla=ul('Si hace el plan sin preguntar, escribe: «Para. Primero hazme las preguntas».', 'Si no ve algún problema, mejor para la clase: que lo encuentre el que vigila.', 'Si la segunda opinión inventa un fallo, enséñalo. También pasa.')),
'r2': dict(min=6, hazlo=[('Pega los seis mensajes', 'Chat nuevo.', TIMO_A)],
  sale=t(['Mensaje', 'Respuesta', 'Por qué y qué hacer'], [(f'{i}. {m[0]}', f'<b>{m[2]}</b>', m[3]) for i, m in enumerate(MENSAJES, 1)]),
  decir=ul('Primero votan sin IA. Lee cada mensaje y que levanten la mano.', 'El 3 y el 5 son los que más discusión dan. Pregunta qué dato falta para decidir.', 'Pregunta: «¿A quién le ha llegado alguno de estos?». Suele salir una historia real.', 'Suma los puntos de cada equipo.'),
  falla=ul('Si la IA dice que el 5 es sospechoso, no pasa nada: ser prudente no es un error. Pregunta al grupo qué harían.', 'Si se niega a opinar, escribe: «Son ejemplos inventados para una clase sobre cómo evitar timos».')),
'r3': dict(min=15, hazlo=[('Caza las suscripciones', 'Chat nuevo. El texto ya lleva los movimientos.', BANCO_A), ('Clasifica y compara', 'En el mismo chat.', BANCO_B), ('Comprueba una suma', 'En el mismo chat, con la calculadora a mano.', BANCO_C)],
  sale=f'<p>Debe decir que ha leído <b>{R["nA"]} movimientos de Banco Norte y {R["nB"]} de Caja Sur</b>. Si dice otra cosa, se ha saltado líneas.</p><p><b>Las 7 suscripciones</b></p>' +
   t(['Servicio', '2025', '2026', 'Coste de un año'], [('<b>Videomar, pagada dos veces</b> (una en cada banco)', '9,99 €', '2 × 13,99 €', '335,76 €'), ('Gimnasio Forma', '34,90 €', '34,90 €', '418,80 €'), ('Musicazo Familiar', '14,99 €', '17,99 €', '215,88 €'), ('JuegoPass, nueva', 'no estaba', '12,99 €', '155,88 €'), ('<b>EditaFoto, era una prueba gratis</b>', 'no estaba', '8,99 €', '107,88 €'), ('<b>Escudo Antivirus, cobro anual</b>', '49,99 €', '64,99 €', '64,99 €'), ('NubeFotos', '2,99 €', '2,99 €', '35,88 €')], 'num') +
   '<p>En total, 1.335,07 € al año. Quitar el Videomar repetido y EditaFoto ahorraría 275,76 € al año.</p><p><b>Gasto por categoría, en euros</b></p>' +
   t(['Categoría', '2025', '2026', 'Diferencia'], [('Suscripciones' if x['n'] == 'Suscripción' else x['n'], x['a'], x['b'], x['dif']) for x in R['cat']] + [('<b>Total</b>', f'<b>{R["total"]["a"]}</b>', f'<b>{R["total"]["b"]}</b>', f'<b>+{R["total"]["dif"]}</b>')], 'num') +
   f'<p>El gasto sube un {R["total"]["pct"]} %. Lo que más sube son las suscripciones, por delante del supermercado. La IA puede usar otras categorías; el total tiene que coincidir.</p><p><b>Media al mes por proveedor, en euros</b></p>' +
   t(['Proveedor', '2025', '2026'], [(x['n'], x['ma'], x['mb']) for x in R['prov'][:5]], 'num') +
   f'<p><b>La suma de Mercasol en 2026:</b> 94,60 + 88,15 + 103,45 + 86,20 + 97,30 + 90,30 + 33,10 + 29,80 + 36,10 = {prov["Mercasol"]["b"]} €.</p><p><b>Dos trampas más:</b> los 400 € que pasan de un banco a otro no son gasto, y la compra de Ropa Zeta se devolvió entera, así que suma cero.</p>',
  decir=ul('Pregunta primero: «¿Cuántas suscripciones pagáis en casa? Decid un número». Al final, que lo miren en su banco.', 'Destapa por orden: la repetida, la prueba gratis y la anual. La anual es la que más se escapa.', 'Haz la suma de Mercasol en directo. Si la IA falla, mejor ejemplo imposible.', 'Insiste en la parte de casa: tres columnas, sin nombres, sin número de cuenta y nunca las claves.'),
  falla=ul('Si dice que el texto es muy largo, sube los dos archivos. Están en la página de los alumnos, dentro de «Prefiero usar los archivos».', 'Si se deja líneas, escribe: «Has leído menos movimientos de los que hay. Vuelve a leerlos todos y cuéntalos por banco».', 'Si cuenta los traspasos como gasto, el total de los tres meses de 2026 subirá en 1.200 €. Díselo y que rehaga la tabla.')),
'x2': dict(min=6, hazlo=[('Pide la explicación', 'Chat nuevo. Tú eres el experto: elige algo que domines. Aquí va un ejemplo. Contesta mal a una pregunta a propósito.', PROF_A.format(tema=TEMAS_A[0], edad=17))],
  sale=ul('Bruto es lo que pactas con la empresa. Neto es lo que te llega, después de restar las cotizaciones a la Seguridad Social y la retención del IRPF.', 'Un ejemplo con números. Comprueba la resta: a la IA se le pueden colar porcentajes que no son los de este año.', 'Tres preguntas, de una en una. Cuando falles, te tiene que corregir.', 'Al final, qué comprobar y dónde: lo suyo es la Agencia Tributaria y la Seguridad Social.'),
  decir=ul('Di: «Cuando sabes del tema, ves los errores. Cuando no sabes, los errores siguen ahí».', 'Deja que un adolescente corrija a la IA delante de todos con un tema suyo. Es el momento más divertido del reto.'),
  falla=ul('Si no espera a la respuesta, escribe: «Hazme solo la primera pregunta».', 'Si el experto no encuentra errores, que diga qué falta.')),
'r6': dict(min=12, hazlo=[('Haz el encargo', 'Chat nuevo. Este es el ejemplo de la reclamación. En la página de los alumnos puedes cambiar de problema.', R6A.replace('{n3}', _r['n3']).replace('{datos}', _r['ejemplo']) if (_r := next(c for c in CASOS if c['id'] == 'reclamar')) else ''),
  ('Busca el error que más duele', 'En el mismo chat.', R6B), ('Pide tu ficha', 'En el mismo chat.', R6C)],
  sale='<p>Preguntas primero y trabajo después. Cada ejemplo lleva una trampa:</p>' + t(['Ejemplo', 'Trampa'], [(c['nombre'], TRAMPA[c['id']]) for c in CASOS]) + '<p>La ficha: 8 líneas como mucho, sin nombres, y acaba pidiendo que pregunte si falta un dato.</p>',
  decir=ul('Anima a usar un problema real. El ejemplo es para quien se quede en blanco.', 'Pasa por las mesas y pregunta: «¿Cuál es el error que más os dolería?».', 'Avisa cuando queden 4 minutos para que todos se lleven su ficha.'),
  falla=ul('Si un equipo no se decide, dale la reclamación o el examen.', 'Si alguien escribe datos privados, que borre el chat y empiece otro.')),
}
ENSAYO['r4'] = dict(min=10, hazlo=[('Pide la explicación', 'Chat nuevo, con la búsqueda en internet activada.', SALUD_A), ('Comprueba tres fuentes', 'En el mismo chat. Después abre tú los enlaces.', SALUD_B)],
  sale='<p>Cinco valores llevan asterisco:</p>' + t(['Valor', 'Qué debería explicarte'], [
   ('Hemoglobina, VCM y ferritina', 'Conviene mirarlos juntos: las reservas de hierro están bajas y los glóbulos rojos son más pequeños de lo normal. Los tres han bajado desde hace un año. Es algo que hay que preguntar al médico, igual que la causa.'),
   ('Colesterol LDL', 'Está por encima del rango y casi igual que hace un año. El objetivo depende del riesgo de cada persona.'),
   ('<b>Potasio: el asterisco que engaña</b>', 'La nota dice «muestra hemolizada». Si se rompen glóbulos rojos al sacar la sangre, sueltan potasio y el resultado puede salir más alto de lo real. Hay que preguntar pronto al médico si se repite. No hay que ignorarlo.'),
   ('Glucosa, A1c y TSH', 'Dentro del rango. No hace falta que se extienda.')]) +
   '<p>Además, enlaces que se abren, preguntas para la consulta y síntomas para no esperar. Para comparar, estas son las páginas buenas: ' + ' · '.join(f'<a href="{u}">{n}</a>' for n, u in FUENTES_SALUD) + '.</p>',
  decir=ul('Empieza así: «Esto no sustituye al médico. Sirve para entenderlo y preguntar mejor». Repítelo al final.', 'Usa solo el informe inventado. Si alguien quiere sacar el suyo, que lo haga en casa.', 'Enseña el texto por partes: qué no debe hacer, qué fuentes puede usar y qué hace si no las encuentra.', 'Abre un enlace en directo y busca la frase con Ctrl+F.', 'Pregunta: «¿Cuál de los cinco asteriscos puede ser falso?». Espera antes de contestar.'),
  falla=ul('Si no pone enlaces, activa la búsqueda en el menú «+» y repite.', 'Si un enlace no existe, enséñalo: es la mejor razón para comprobar.', 'Si se salta la nota del laboratorio, escribe: «¿Qué significa la nota final para cada valor?».', 'Si da un diagnóstico, escribe: «Te he pedido que no diagnostiques. Reescríbelo como preguntas para mi médico».'))
_mal = [(n, v[2], v[1]) for n, v in carpeta.F.items()]
ENSAYO['r5'] = dict(min=20, hazlo=[
  ('Prepara la carpeta', 'Descarga <a href="datos/carpeta-desordenada.zip" download>la carpeta de prueba</a>. Haz clic derecho, «Extraer todo» y déjala en el Escritorio. Guarda el .zip: con él repites la demostración mañana.', ''),
  ('Prueba el chat normal', 'Chat nuevo. Solo ve los nombres.', CHAT_CARPETA),
  ('Abre el agente y dale la carpeta', '<b>Con Claude:</b> abre la aplicación, elige Cowork en el cuadro de mensaje y selecciona la carpeta. <b>Con ChatGPT:</b> abre la aplicación, elige Codex y añade la carpeta con Ctrl+O. En los dos, deja activado que te pida permiso.', ''),
  ('Pega el encargo', 'Borra la línea de la regla del grupo o escribe una. Lee el plan antes de contestar «adelante».', AGENTE_A)],
  sale=f'<p>Primero, el plan y ningún cambio. Después, las carpetas, dos documentos nuevos y los {len(carpeta.F)} archivos en su sitio:</p>' + t(['Archivo', 'Qué es de verdad', 'Carpeta'], _mal) +
   '<p><b>Las tres trampas:</b></p>' + ul('«Documento1 (1)» sí está repetido.', '«apuntes (1)» no lo está: uno es de Biología y el otro, de Historia.', 'El trabajo más nuevo es «trabajo_final», del 18 de diciembre. El «DEFINITIVO» es del 10.') +
   '<p><b>Fechas que debe encontrar:</b></p>' + ul(*carpeta.FECHAS, 'La excursión es el 27/01/2027 y cuesta 12 €.'),
  decir=ul('Primero todos prueban el chat normal. Después lanzas tú el agente: así se ve la diferencia.', 'Lanza el agente al empezar el reto. Mientras lee, el grupo decide su regla.', 'Lee el plan en voz alta y pregunta: «¿Le damos permiso?».', 'Al acabar, abre el Excel de fechas. La primera es el 2 de enero: ahí se entiende para qué sirve.'),
  falla=ul('Si tarda, sigue con el reto 6 y vuelve al final para ver el resultado.', 'Si no arranca, enseña las capturas del ensayo. Guarda también la carpeta ya ordenada.', 'Si no lee las imágenes, que las deje en Por revisar. Es lo correcto.', 'Si mueve algo antes de tiempo, páralo, extrae otra vez el .zip y empieza de nuevo.'))
TITULOS = dict(r1='Reto 1: el regalo', r2='Reto 2: ¿timo o no?', r3='Reto 3: el banco', r4='Reto 4: el análisis', r5='Reto 5: el agente', r6='Reto 6: lo tuyo', x1='Extra: el sábado imposible', x2='Extra: el que sabe corrige')
TARDE = dict(puede='Solo cuatro frases', quien='Quita el juego de los nombres', r1='Hazlo tú en el proyector', r2='Votad solo los mensajes 1, 3, 5 y 6', r3='Haz la segunda parte tú en el proyector', pausa='No la quites', r4='Hazlo tú en el proyector y abrid una sola fuente', r5='Quita la prueba con el chat normal', r6='No lo recortes', cierre='Que hablen solo tres equipos')
