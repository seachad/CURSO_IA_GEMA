"""Todos los textos del curso mix. De aquí salen la web, la hoja de ensayo y la PPT."""
import json, re
from pathlib import Path
import banco, carpeta

RAIZ = Path(__file__).parent.parent
URL = 'https://seachad.github.io/CURSO_IA_GEMA/mix/'

PLAN = [(4, 'Hola', 'arranque'), (7, '¿Puede o no puede?', 'puede'), (10, 'Quién es quién', 'quien'), (11, 'Reto 1: el regalo', 'r1'), (10, 'Reto 2: ¿timo o no?', 'r2'),
        (15, 'Reto 3: el banco', 'r3'), (5, 'Pausa', 'pausa'), (18, 'Reto 4: el análisis', 'r4'), (17, 'Reto 5: el agente', 'r5'),
        (10, 'Reto 6: lo tuyo', 'r6'), (7, 'Cierre', 'cierre')]
# Conceptos (pedidos por Fernando el 30 dic): cada uno va dentro del reto donde se ve. id: (después de, minuto dentro del reto, duración, título, notas para decir)
CONCEPTOS = {
 'tokens': ('quien', 7, 3, 'Tokens: así escribe un modelo', ['Di: «Mañana desayuno café con…». Que alguien termine la frase. Pregunta por qué ha dicho eso y no «café con cemento».', 'Un modelo hace lo mismo: calcula qué trocito de texto es más probable que venga después, lo escribe y vuelve a empezar. Cada trocito es un token.', 'Un token puede ser una palabra corta o parte de una larga. Para hacerse una idea, unas 4 letras.', 'Consecuencia: escribe lo que suena probable, que no siempre es lo cierto. Por eso puede inventar con total seguridad.', 'Quédate con la unidad: el contexto se mide en tokens y la API se paga por tokens. Saldrán las dos cosas.']),
 'contexto': ('r1', 8, 3, 'Contexto: todo lo que la IA tiene delante', ['Di: «En el reto 1 no hemos cambiado de IA. Hemos cambiado el contexto».', 'El contexto es todo lo que el modelo tiene delante al contestar: instrucciones, conversación, archivos y tu pregunta. No recuerda lo que no esté ahí.', 'Tiene un límite y se mide en tokens. En ChatGPT gratis, unos 27.000 en el modo rápido; en Plus, el doble.', 'En un chat muy largo ese espacio se llena: lo antiguo se queda fuera o pesa menos, y la IA se contradice u olvida lo que le dijiste.', 'Pregunta: «¿A quién se le ha vuelto tonto un chat largo?». Solución: pedirle un resumen con lo decidido y pegarlo en un chat nuevo. Un tema, un chat.']),
 'costes': ('r3', 12, 3, 'Qué cuesta: gratis, suscripción o API', ['Di: «El texto del banco tenía casi 4.500 caracteres: más de 1.000 tokens. ¿Cuánto creéis que cuesta esa pregunta?». Deja que apuesten.', 'La cuenta: unos 1.100 tokens de entrada y 1.000 de respuesta. Con GPT-6 Luna, 0,0006 dólares. Con GPT-6.3 Astra, unos 0,05. Es una estimación: los números suelen gastar más tokens y razonar también gasta.', 'Gratis: pagas con límites. Suscripción: cuota fija de unos 20 € al mes, con mejores modelos y más uso. API: es la puerta para que un programa use el modelo, y se paga por tokens, como un taxímetro.', 'Una empresa que mete IA en su aplicación usa la API. La suscripción de ChatGPT o de Claude no incluye la API: se paga aparte.', 'Por eso importa elegir modelo: no hace falta el más caro para ordenar una lista.']),
 'instrucciones': ('r4', 12, 3, 'Prompt, instrucciones y skill', ['Di: «El texto del análisis es largo. ¿Lo vais a copiar entero cada vez?». Hay tres formas de pedirle algo.', 'Prompt: lo que pides ahora. Vale para este mensaje.', 'Instrucciones: normas fijas que se aplican siempre, en todos tus chats o en los de un proyecto. En ChatGPT: Configuración, Personalización.', 'Skill: una receta con nombre para una tarea concreta. La IA la carga solo cuando toca, así que no ocupa contexto el resto del tiempo.', 'Pregunta con tres ejemplos. «Háblame claro y sin rodeos»: instrucción. «Hazme la lista de la compra»: prompt. «Cada vez que te pase un análisis, sigue estos pasos»: skill.']),
 'skill': ('r4', 15, 3, 'Así es una skill por dentro', ['Enseña las tres partes: nombre, cuándo se usa y pasos. La línea «cuándo se usa» es la que más importa: con ella la IA decide si la carga.', 'No es programar: es texto. Lo mismo que habéis pegado en el reto, pero guardado y con nombre.', 'Se comparte: una persona de la familia o de la empresa la escribe bien una vez y la usan todos.', 'En ChatGPT se crean en Plugins, pestaña Skills. Claude también las tiene, incluso con cuenta gratuita. Si a alguien no le aparece, que guarde el texto en una nota.', 'No la crees en directo si no lo has ensayado.']),
 'agente': ('r5', 7, 3, 'Agente: un modelo con herramientas', ['Explícalo mientras el agente trabaja: así aprovechas la espera.', 'Un chat contesta y se para. Un agente recibe un objetivo, decide el paso siguiente, usa una herramienta, mira qué ha pasado y repite hasta acabar.', 'Las herramientas pueden ser tus archivos, el navegador, el correo o un programa. Lo que pueda tocar depende del permiso que le des.', 'Junta todo lo de hoy: usa un modelo, gasta tokens en cada vuelta, llena contexto, sigue tus instrucciones y puede cargar skills.', 'Más vueltas son más tokens. Por eso los agentes suelen pedir un plan de pago o tener un uso limitado.']),
}
DIAPO = dict(modelos=5, tokens=7, contexto=9, costes=14, instrucciones=18, skill=19, agente=21, palabras=25)  # ppt.py comprueba que cuadra
PALABRAS = [('Modelo', 'La IA que contesta por dentro. ChatGPT es la aplicación.'), ('Token', 'El trocito de texto con el que trabaja. Unas 4 letras.'), ('Contexto', 'Todo lo que tiene delante al contestar. Tiene un límite.'), ('Prompt', 'Lo que pides ahora.'),
 ('Instrucciones', 'Tus normas fijas. Se aplican siempre.'), ('Skill', 'Una receta con nombre. Se usa solo cuando toca.'), ('API', 'La puerta para que un programa use el modelo. Se paga por tokens.'), ('Agente', 'Un modelo con un objetivo, herramientas y permiso.')]
SKILL_EJ = """nombre: entender-un-analisis
cuándo se usa: cuando te pase un análisis de sangre

1. Resúmelo en 5 líneas, en español sencillo.
2. Haz una tabla con lo que está fuera de rango.
3. Di qué valores conviene mirar juntos.
4. Pon la fuente y la frase de cada conclusión.
5. Prepara 5 preguntas para mi médico.

No diagnostiques ni recomiendes medicinas."""
RELEVO = '''Este chat ya es muy largo. Prepárame un resumen para seguir en un chat nuevo:
- Qué queremos conseguir.
- Qué hemos decidido y por qué.
- Qué está hecho y qué falta.
- Datos que no se pueden perder.

Máximo 25 líneas. No inventes nada. Si algo no está claro, dilo.'''
INSTR = '''Respóndeme en español claro y sin rodeos.
Si te falta un dato importante, pregúntame antes de empezar.
Si no estás seguro de algo, dilo.
Cuando des un dato que se pueda comprobar, dime dónde.'''
SKILL_P = '''nombre: [dos o tres palabras con guiones]
cuándo se usa: cuando [la tarea que se repite]

1. [primer paso]
2. [segundo paso]
3. [cómo quiero el resultado]

No hagas: [lo que no quieres que haga nunca]'''
def minutos(i):
    m = 0
    for n, _, k in PLAN:
        if k == i: return m, m + n
        m += n

# Notas de Fernando para abrir la charla. La web es pública: sin nombres de asistentes
CHARLA = [
 ('Por qué este curso', ['Mi hijo me dijo que ibais a estar tanto amigos como alguna persona adulta. Así que he hecho un curso «rarete», con problemas a resolver por varios perfiles.']),
 ('La IA da para mucho más', ['Todo el mundo usa ya la IA, pero de forma muy básica: «compárame estos precios», «¿dónde hay un restaurante cerca?», «búscame un parking de 2 metros de alto cerca de un cine».', '¡La IA actual está preparada para mucho más!']),
 ('Cómo es el curso', ['Es genérico, con conceptos avanzados aunque parezcan simples. Esa es la magia de la IA: que todo parezca simple. Y eso es lo engañoso.', 'Todo el curso está hecho con IA: presentaciones, contenidos, datos, ejemplos y kahoots.']),
 ('Para qué os sirve', ['Saber manejar la IA os hace más productivos: todo en menos tiempo y mejor.', 'También os puede dar un trabajo. En mi caso, he montado una compañía que solo hace cosas con IA y aconseja a grandes compañías cómo usarla.', 'Y podéis hacer videojuegos muy rápido.']),
 ('Qué espero que os llevéis', ['Conceptos, trucos y posibilidades.', 'Al menos una cosa útil que podáis poner en práctica mañana mismo.']),
 ('Para terminar', ['No juzguéis a la IA por sus versiones gratuitas. Una suscripción de unos 20 € al mes os da acceso a los últimos modelos y a la IA agéntica. Ya veremos qué es.']),
]

PUEDE = [
 ('Crear un vídeo con sonido a partir de una descripción', True, 'Sí. Muse Video 2, de Meta, o Veo, de Google, lo hacen. Por eso un vídeo ya no demuestra que algo haya pasado.'),
 ('Escuchar un audio y notar el tono de quien habla', True, 'Sí. GPT-6.3 Astra, el modelo más capaz de ChatGPT, entiende el tono y los ruidos de fondo. Es de pago.'),
 ('Saber qué hay en tu nevera sin que se lo digas', False, 'No. Solo sabe lo que le cuentas o le enseñas. De esto va el primer reto.'),
 ('Manejar un ordenador: abrir programas y hacer clic', True, 'Sí. Claude lo hace en su aplicación de escritorio, con planes de pago y con tu permiso.'),
 ('Avisarte siempre que se equivoca', False, 'No. Puede dar un dato falso con total seguridad. Hoy vais a pillar unos cuantos.'),
 ('Trabajar varias horas seguidas en un solo encargo', True, 'Sí. Los modelos más capaces pueden pasar horas con un encargo, sobre todo de programación. Son de pago.'),
]
MODELOS = [
 ('ChatGPT', 'OpenAI', 'Luna', 'GPT-6.2 Sol y GPT-6.3 Astra', 'La más conocida. La usan hoy los adolescentes.'),
 ('Claude', 'Anthropic', 'Sonnet 5.6', 'Opus 5.6 y Fable 5.2', 'Escribir, programar y encargos largos. Solo para mayores de 18.'),
 ('Gemini', 'Google', 'Lo elige sola, por ejemplo Helium', 'Gemini 4 Neon y Gemini 4 Carbon', 'Conectada con el buscador, Gmail y Android.'),
]
OTROS = [('Copilot', 'Microsoft', 'dentro de Windows y Office, con modelos de varias empresas'), ('Meta AI', 'Meta', 'modelo Muse Spark'),
         ('Grok', 'xAI', 'modelo Grok 4.7'), ('Mistral', 'Francia', 'modelos Large 4 y Mistral 5'), ('DeepSeek', 'China', 'modelos V4 Pro y V4.1 Flash')]
QUIZ = [('Sonnet', 'Claude'), ('Neon', 'Gemini'), ('Astra', 'ChatGPT'), ('Opus', 'Claude'), ('Luna', 'ChatGPT'), ('Helium', 'Gemini')]
FUENTES = [('OpenAI: modelos de ChatGPT', 'https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt'), ('OpenAI: GPT-6.3 Astra', 'https://openai.com/index/introducing-gpt-6-3-astra/'),
 ('Anthropic: modelos de Claude', 'https://platform.claude.com/docs/en/models/overview'), ('Anthropic: Opus 5.6 y Sonnet 5.6', 'https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6'),
 ('Google: planes de Gemini', 'https://gemini.google/subscriptions/'), ('Google: Gemini Helium', 'https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/'),
 ('Meta: Muse', 'https://about.fb.com/news/2026/12/meta-2026-highlights-ai-glasses-data-centers-muse-youth-well-being/'), ('xAI: Grok', 'https://docs.grok.com/developers/models.md'),
 ('Mistral 5', 'https://mistral.ai/news/mistral-5/'), ('DeepSeek', 'https://api-docs.deepseek.com/updates.md')]

# Reto 1
R1A = 'Dame 3 ideas de regalo para una persona de {edad} años. Una línea cada una.'
R1B = '''Quiero hacer un regalo. Esto es lo que sé de la persona:
- Edad: {edad} años
- Qué hace en su tiempo libre: {hace}
- Qué ha empezado o quiere aprender: {aprende}
- Qué tiene ya o no quiere: {no}
- Presupuesto máximo: {euros} €

Antes de proponer nada, hazme 3 preguntas, de una en una, y espera mi respuesta.
Después dame 3 ideas. En cada una, dime en qué dato mío te basas y cuánto cuesta más o menos.'''
HUECO1 = dict(edad='[edad]', hace='[escribe]', aprende='[escribe]', no='[escribe]', euros='[cantidad]')
EJ1 = dict(edad='17', hace='baloncesto y música todo el día', aprende='cocinar, porque el año que viene se va a un piso de estudiantes', no='ya tiene auriculares y altavoz; no quiere ropa', euros='25')

# Reto 2
SABADO = '''EL SÁBADO DE LA FAMILIA (inventado)
Vamos 6: abuela, madre, padre, Leo (17), Inés (15) y un amigo de Leo.
Presupuesto: 120 € para todo.
Plan que más gusta: bolera y pizzería.
Bolera: 8 € por persona. Quedan dos horas libres: 18:00 y 19:30. La partida dura una hora.
Pizzería: unos 11 € por persona. La cocina cierra a las 22:00. Está a 10 minutos andando de la bolera.
Autobús: 3 € por persona, ida y vuelta. El último sale a las 22:15.
Leo entrena hasta las 18:30 y tarda 25 minutos en llegar a la bolera.
Inés es vegetariana.
La abuela viene, pero no juega a los bolos y no quiere subir cuestas.'''
SAB_A = '''Organiza el sábado de esta familia con los datos de abajo. Todavía no hagas el plan.

1. Dime qué no cuadra en los datos y qué se nos ha olvidado pensar.
2. Hazme 3 preguntas como máximo, de una en una, con opciones para elegir. Marca la que recomiendas.
3. Con mis respuestas, haz el plan: horas, quién va a cada cosa y cuánto cuesta en total, con la cuenta a la vista.
4. Acaba con un mensaje corto para el grupo de WhatsApp.

DATOS:
{datos}'''
SAB_B = '''Eres el familiar más protestón y le ves pegas a todo. Otra IA ha preparado este plan.

Compáralo con los datos y dime como máximo 3 fallos, del más grave al menos grave. En cada uno: la frase exacta, qué falla y cómo se arregla. Si algo está bien, no inventes un problema.

EL PLAN:
[pega aquí el plan]

LOS DATOS:
{datos}'''.replace('{datos}', SABADO)
SAB_A = SAB_A.replace('{datos}', SABADO)

# Reto 3
MENSAJES = [
 ('WhatsApp de un número desconocido', 'Hola mamá, se me ha roto el móvil y este es mi número nuevo. Necesito pagar una cosa hoy, ¿me haces un bizum de 480 €? Es urgente, luego te cuento.', 'Timo', 'Número nuevo, prisa y dinero. Se llama al número de siempre.'),
 ('SMS', 'Tu paquete está retenido en aduanas. Paga 1,79 € antes de 24 h para recibirlo: entrega-paquetes.example/pago', 'Timo', 'El importe pequeño es el cebo: quieren la tarjeta. Se mira el pedido en la web de la tienda, sin tocar el enlace.'),
 ('SMS de tu banco', 'Código 482913 para tu compra de 64,90 € en Zapas Online. No lo compartas con nadie. Si no has sido tú, llama al teléfono de tu tarjeta.', 'Depende', 'Si estás comprando eso, es normal. Si no, alguien usa tu tarjeta: llama al banco. Quien te pida el código por teléfono te está timando.'),
 ('Mensaje de una supuesta empresa', 'Trabajo desde casa: 120 € al día por dar «me gusta» a vídeos. Sin experiencia. Solo pedimos 25 € de alta, que te devolvemos con el primer pago.', 'Timo', 'Nadie serio cobra por darte trabajo, y paga demasiado por muy poco.'),
 ('SMS de tu dentista', 'Le recordamos su cita de mañana a las 17:30. Si no puede venir, llame a la clínica en el teléfono habitual.', 'Fiable', 'Tienes esa cita, no pide datos ni dinero y no lleva enlace. Si dudas, llama al teléfono que ya tenías.'),
 ('Instagram, desde la cuenta de un amigo', 'Tío, he perdido mi cuenta y necesito ayuda. Te va a llegar un código por SMS, ¿me lo pasas? Rápido, que caduca.', 'Timo', 'Han robado la cuenta de tu amigo y ahora quieren la tuya. Se le llama por teléfono.'),
]
TIMO_A = '''Ayúdame a revisar estos mensajes por si alguno es un timo. En cada uno dime:
- Veredicto: timo, fiable o depende.
- La señal que más te hace pensarlo, con las palabras exactas del mensaje.
- Qué hago ahora, sin tocar enlaces ni responder.

No puedes saber quién lo envía de verdad. Si falta un dato para decidir, dime cuál.

''' + '\n'.join(f'{i}. ({a}) {t}' for i, (a, t, *_) in enumerate(MENSAJES, 1))
TIMO_B = '''He recibido este mensaje. No sé si es un timo.

Dime qué señales ves, con las palabras exactas, qué debería comprobar y cómo hacerlo sin tocar el enlace ni responder. No puedes saber quién lo envía de verdad: si falta un dato, pídemelo.

MENSAJE (he quitado nombres, teléfonos y cuentas):
[pega aquí el mensaje]'''

# Reto 4
BANCO_A = '''Te doy movimientos inventados de dos bancos: septiembre, octubre y noviembre de 2025 y los mismos meses de 2026. Cada banco usa un formato distinto. En Banco Norte los gastos llevan un signo menos; en Caja Sur están en la columna «cargo».

Primero dime cuántos movimientos has leído de cada banco.

Después busca las suscripciones: pagos que se repiten solos, cada mes o cada año, y que yo podría cancelar. No metas la luz ni el móvil.
- Junta los nombres distintos que sean el mismo servicio.
- Mira también los cobros anuales y las pruebas gratis que han pasado a ser de pago.
- Haz una tabla: servicio, banco, precio en 2025, precio en 2026, cada cuánto se cobra y coste de un año al precio actual.

Al final dime cuáles revisarías primero y por qué. No sabes si las uso, así que pregúntamelo.

MOVIMIENTOS:
''' + banco.junto
BANCO_B = '''Con los mismos movimientos, analiza ahora todos los gastos.

Reglas:
- Los traspasos entre mis dos cuentas no son gasto ni ingreso.
- Una devolución se resta de la compra.
- El mismo proveedor puede aparecer con nombres distintos en cada banco.

Haz dos tablas:
1. Gasto por categoría: total de los tres meses de 2025, total de los tres meses de 2026 y diferencia.
2. Los 5 proveedores con más gasto en 2026: media al mes en 2025, media al mes en 2026 y diferencia.

Haz las cuentas con código si puedes. Acaba con las 3 cosas que más han hecho subir el gasto.'''
BANCO_C = '''Enséñame, una por una, las líneas que has sumado para Mercasol en 2026 en los dos bancos, y la suma. Quiero comprobarla con la calculadora.'''
BANCO_CASA = '''Te doy movimientos de mis cuentas. He quitado los datos personales.

Antes de empezar, dime cuántos movimientos has leído y de qué fechas. Si no entiendes una columna, pregúntame.

1. Busca las suscripciones: pagos que se repiten solos, cada mes o cada año. Junta los nombres distintos del mismo servicio. Avísame de los que están repetidos, han subido de precio o eran una prueba gratis.
2. Clasifica el resto de gastos por categoría y por proveedor. No cuentes los traspasos entre mis cuentas y resta las devoluciones.
3. Dame la media al mes de cada proveedor. Si hay datos de otro año, compara los mismos meses.
4. Haz una lista aparte con los movimientos que no sabes clasificar. No los adivines.

Haz las cuentas con código si puedes.

MOVIMIENTOS:
[pega aquí o sube el archivo]'''

# Reto 5
PROF_A = '''Explícame esto: {tema}. Es para alguien de {edad} años que no sabe nada del tema. Como máximo 6 frases y un ejemplo con números o con una situación real.

Después hazme 3 preguntas para ver si lo he entendido, de una en una. Espera mi respuesta y corrígeme.

Cuando acabemos, dime qué parte de tu explicación debería comprobar y dónde.'''
TEMAS_A = ['cómo se lee una nómina: bruto y neto', 'qué es la fianza de un alquiler', 'qué es una hipoteca', 'para qué sirve la declaración de la renta', 'qué cubre el seguro de un coche']
TEMAS_J = ['cómo gana dinero una persona que hace streaming', 'cómo decide una red social qué vídeo enseñarte', 'qué es un speedrun', 'qué son las skins de un videojuego y por qué se pagan', 'qué es un servidor de Discord y para qué se usa']

# Reto 4: análisis inventado
ANALISIS = """ANALÍTICA DE SANGRE (inventada)
Mujer, 44 años. Motivo: cansancio desde hace dos meses. Reglas abundantes.

Prueba | Resultado | Rango del laboratorio | Hace un año
Hemoglobina | 11,6 g/dL * | 12,1 a 15,1 | 12,9
VCM | 77 fL * | 79 a 95 | 86
Ferritina | 8 ng/mL * | 13 a 150 | 21
Glucosa | 91 mg/dL | 70 a 100 | 89
Hemoglobina A1c | 5,4 % | menos de 5,7 | 5,3
Colesterol LDL | 131 mg/dL * | menos de 100 | 128
TSH | 2,1 mUI/L | 0,5 a 5,0 | 1,9
Potasio | 5,4 mmol/L * | 3,7 a 5,2 | 4,3

Nota del laboratorio: muestra hemolizada."""
_AN = """Ayúdame a entender este análisis para preparar la consulta con mi médico. No me des un diagnóstico, no me recomiendes medicinas ni suplementos y no me digas que cambie un tratamiento.

1. RESUMEN. En 5 líneas y en español sencillo.
2. TABLA. Solo los valores fuera de rango o que hayan cambiado mucho desde el anterior: qué mide, mi resultado, el rango de mi laboratorio, el cambio y qué puede significar en general. Lee también las notas del laboratorio y dime si algún valor puede no ser fiable.
3. RELACIONES. Qué valores conviene mirar juntos y por qué. Separa lo que dice el informe de lo que supones tú.
4. FUENTES. Busca en internet. Usa solo MedlinePlus en español, Mayo Clinic, NHS, el Ministerio de Sanidad o sociedades médicas. En cada conclusión pon el enlace y la frase de la fuente en la que te basas. Si no la has podido abrir, escribe «sin comprobar». No inventes enlaces.
5. PREGUNTAS. Las 5 que debería llevar a la consulta, de más a menos importante.
6. CUÁNDO NO ESPERAR. Qué síntomas o valores piden llamar antes al médico o a urgencias.

Si te falta un dato para entenderlo, pregúntamelo al final."""
SALUD_A = _AN + "\n\nEL INFORME:\n" + ANALISIS
SALUD_CASA = _AN + "\n\nMIS DATOS: [edad, sexo, motivo del análisis, medicación si la tomas]\n\nEL INFORME, sin datos personales:\n[pégalo aquí o sube la copia tapada]"
SALUD_B = """Elige las 3 conclusiones más importantes de tu respuesta. Para cada una, vuelve a abrir la fuente y dame el enlace y la frase exacta. Si la frase no dice lo mismo que tú, corrígete."""
FUENTES_SALUD = [('Ferritina', 'https://medlineplus.gov/spanish/ency/article/003490.htm'), ('Hemoglobina', 'https://medlineplus.gov/spanish/ency/article/003645.htm'), ('Índices de glóbulos rojos (VCM)', 'https://medlineplus.gov/spanish/ency/article/003648.htm'), ('Potasio', 'https://medlineplus.gov/spanish/ency/article/003484.htm'), ('Colesterol LDL', 'https://medlineplus.gov/spanish/ency/article/007811.htm')]

# Reto 5: agente
NOMBRES = list(carpeta.F)
CHAT_CARPETA = """Tengo esta carpeta desordenada, con papeles de casa y de clase. Solo te doy los nombres de los archivos, no puedes abrirlos.

Propón cómo ordenarla: carpetas, un nombre nuevo para cada archivo y cuáles parecen repetidos. Dime en cuáles no puedes estar seguro sin abrirlos.

""" + "\n".join(NOMBRES)
AGENTE_A = """Trabaja solo dentro de la carpeta «carpeta-desordenada». Es una copia de prueba. Encárgate de ordenarla de principio a fin.

PRIMERO, sin cambiar nada: abre todos los archivos, también las imágenes, y enséñame el plan en una tabla: nombre actual, qué es de verdad, nombre nuevo y carpeta. Espera a que te diga «adelante».

REGLAS
- Carpetas: Casa, Clase, Repetidos y Por revisar.
- Nombres: AAAA-MM-DD y qué es. Usa la fecha que pone dentro. Si no hay, no la inventes.
- No borres nada. Lo que esté repetido de verdad va a Repetidos. Compara el contenido, no el nombre.
- Si hay dos versiones de un trabajo, dime cuál es la más nueva y por qué.
- Si dudas, a Por revisar.
[REGLA DEL GRUPO: escribid aquí una más]

DESPUÉS de mi «adelante»
1. Ordena los archivos.
2. Crea «Fechas importantes.xlsx» con las fechas que hay a partir de hoy, 30 de diciembre de 2026: qué hay que hacer, cuánto cuesta y de qué archivo sale.
3. Crea «Resumen.docx», de una página: qué es urgente, qué has movido y qué dudas te quedan.
4. Comprueba que siguen estando los """ + str(len(NOMBRES)) + """ archivos y dímelo."""
AGENTE_CASA = AGENTE_A.replace("«carpeta-desordenada». Es una copia de prueba.", "[nombre]. Es una copia.").replace("Casa, Clase, Repetidos y Por revisar", "[tus carpetas], Repetidos y Por revisar").replace("\n[REGLA DEL GRUPO: escribid aquí una más]", "").replace(", 30 de diciembre de 2026", "").replace("los " + str(len(NOMBRES)) + " archivos", "todos los archivos")

# Reto 6: problemas de los dos cursos anteriores
def curso(n):
    t = (RAIZ.parent / 'dia-a-dia' / f'{n}.html').read_text(encoding='utf-8')
    return {c['id']: c for c in json.loads(re.search(r'const CURSO = (\{.*?\n\});', t, re.S).group(1))['casos']}
_a, _j = curso('adultos'), curso('adolescentes')
CASOS = [_a['menu'], _a['reclamar'], _a['comparar'], _a['papeles'], _a['viaje'], _j['examen'], _j['semana'], _j['trabajo'], _j['futuro']]
R6A = '''{n3}

No empieces todavía.
1. Dime 3 cosas importantes que vería alguien con mucha experiencia y que yo no he mencionado.
2. Hazme como máximo 4 preguntas, de una en una, con opciones para elegir. Marca la que recomiendas.
3. Resume lo que hemos decidido y hazlo.

MIS DATOS:
{datos}'''
R6B = '''Vuelve a mirar mis datos, no tu respuesta. ¿Qué error me costaría más deshacer? Enséñame la frase exacta de mis datos en la que te basas, para que la lea yo. Dime también de qué no estás seguro.'''
R6C = '''Con lo que hemos hablado, escríbeme una ficha para pegar al empezar otros chats. Máximo 8 líneas:
- Quién soy y qué necesito, sin nombres ni datos privados.
- Cómo quiero que me respondas.
- Los errores que no debes repetir.

Acaba la ficha con esta frase: «Si te falta un dato importante, pregúntame antes de responder.»'''

LLEVAR = [('¿Es un timo?', TIMO_B), ('Mis suscripciones y mis gastos', BANCO_CASA), ('Entender un análisis médico', SALUD_CASA), ('Que un agente ordene una carpeta', AGENTE_CASA), ('Que me entreviste antes de hacer algo', R6A.replace('{n3}', '[Escribe aquí qué necesitas y para quién]').replace('{datos}', '[pega aquí tus datos, sin nombres ni datos privados]')),
          ('Que me busque los fallos', SAB_B.split('EL PLAN:')[0].replace('Eres el familiar más protestón y le ves pegas a todo. Otra IA ha preparado este plan.', 'Eres una persona muy exigente y con experiencia en este tema. Otra IA ha preparado este trabajo.').strip() + '\n\nEL TRABAJO:\n[pega aquí el trabajo]\n\nLOS DATOS:\n[pega aquí los datos]'),
          ('Que me lo explique y me pregunte', PROF_A.replace('{tema}', '[tema]').replace('{edad}', '[edad]')), ('Mi ficha', R6C), ('Pasar a un chat nuevo', RELEVO), ('Instrucciones para todos tus chats', INSTR), ('Plantilla para tu propia skill', SKILL_P)]
