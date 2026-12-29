"""python3 ppt.py: genera ../ia-mix.pptx"""
import io
import qrcode
from pptx import Presentation
from pptx.util import Inches as I, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from textos import *
import banco, carpeta
R = banco.R
C = lambda h: RGBColor.from_string(h)
TINTA, AM, VE, SU, RO, BL = map(C, ('1C2340', 'FFD166', 'B9EF5A', 'EEF0F8', 'C2341D', 'FFFFFF'))
P = Presentation(); P.slide_width, P.slide_height = I(13.333), I(7.5)
TIT = P.slide_layouts[5]
ph = TIT.placeholders[0]; ph.left, ph.top, ph.width, ph.height = I(.7), I(.45), I(11.9), I(.95)

def texto(tf, lineas, tam=20, color=TINTA, neg=False, al=None):
    tf.word_wrap = True
    for i, l in enumerate(lineas if isinstance(lineas, list) else [lineas]):
        p = tf.paragraphs[0] if not i else tf.add_paragraph()
        if al: p.alignment = al
        p.space_after = Pt(6)
        for j, x in enumerate(l.split('**')):
            if x: r = p.add_run(); r.text = x; r.font.size = Pt(tam); r.font.color.rgb = color; r.font.bold = neg or j % 2 == 1
def dia(titulo, notas, fondo=None, color=TINTA):
    s = P.slides.add_slide(TIT); t = s.shapes.title; t.text_frame.text = titulo; t.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE; t.text_frame.word_wrap = True
    p = t.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.LEFT; f = p.runs[0].font; f.size, f.bold, f.color.rgb = Pt(36), True, color
    if fondo is not None: s.background.fill.solid(); s.background.fill.fore_color.rgb = fondo
    s.notes_slide.notes_text_frame.text = notas; return s
def caja(s, x, y, w, h, lineas, fondo=SU, tam=20, color=TINTA, neg=False, borde=False, medio=False, al=None):
    b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(x), I(y), I(w), I(h)); b.shadow.inherit = False
    b.fill.solid(); b.fill.fore_color.rgb = fondo
    if borde: b.line.color.rgb = TINTA; b.line.width = Pt(1.5)
    else: b.line.fill.background()
    tf = b.text_frame; tf.margin_left = tf.margin_right = I(.2); tf.margin_top = tf.margin_bottom = I(.12); tf.vertical_anchor = MSO_ANCHOR.MIDDLE if medio else MSO_ANCHOR.TOP
    texto(tf, lineas, tam, color, neg, al or PP_ALIGN.LEFT); return b
def libre(s, x, y, w, h, l, tam=20, color=TINTA, neg=False): texto(s.shapes.add_textbox(I(x), I(y), I(w), I(h)).text_frame, l, tam, color, neg)
def tabla(s, x, y, w, anchos, filas, tam=16, alto=.42):
    t = s.shapes.add_table(len(filas), len(filas[0]), I(x), I(y), I(w), I(alto * len(filas))).table
    for i, a in enumerate(anchos): t.columns[i].width = I(a)
    for i, f in enumerate(filas):
        t.rows[i].height = I(alto)
        for j, v in enumerate(f):
            c = t.cell(i, j); c.fill.solid(); c.fill.fore_color.rgb = TINTA if not i else BL if i % 2 else SU; c.vertical_anchor = MSO_ANCHOR.MIDDLE
            c.margin_top = c.margin_bottom = I(.04); texto(c.text_frame, v, tam, BL if not i else TINTA, not i); c.text_frame.paragraphs[0].space_after = Pt(0)
def roles(s, k):
    from build import PAPEL
    for i, (c, t, _) in enumerate(PAPEL[k]): caja(s, .7 + i * 5.95, 1.45, 5.95, .6, {'Con ordenador': 'Con ordenador: haz el tuyo', 'Si solo miras': 'Si solo miras: elige qué resolvemos'}.get(t, t), AM if c == 'ad' else VE, 20, neg=True, medio=True)
def nums(s, items, y=2.4, x=.7, w=11.9, paso=1.05, tam=22):
    for i, l in enumerate(items):
        o = s.shapes.add_shape(MSO_SHAPE.OVAL, I(x), I(y + i * paso), I(.55), I(.55)); o.shadow.inherit = False; o.fill.solid(); o.fill.fore_color.rgb = TINTA; o.line.fill.background()
        o.text_frame.margin_left = o.text_frame.margin_right = 0; texto(o.text_frame, str(i + 1), 18, BL, True, PP_ALIGN.CENTER); o.text_frame.paragraphs[0].space_after = Pt(0); o.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        libre(s, x + .75, y + i * paso - .02, w - .75, .9, l, tam)
def kahoot(s, frase, y=1.9, entra='**Abre kahoot.it en el móvil** y escribe el PIN que verás al cambiar de pantalla.'):
    caja(s, .7, y, 11.9, 1.7, 'kahoot.it', BL if s.background.fill.type == 1 else TINTA, 66, color=TINTA if s.background.fill.type == 1 else BL, neg=True, medio=True, al=PP_ALIGN.CENTER)
    libre(s, .7, y + 2.1, 11.9, 1.6, [entra, frase], 28)
def reserva(titulo, notas):
    s = dia(titulo, 'DIAPOSITIVA DE RESERVA, oculta. Úsala solo si Kahoot falla: se vota a mano alzada. ' + notas); s._element.set('show', '0'); return s
mn = lambda k: 'MINUTO {} A {}. '.format(*minutos(k))

s = dia('IA mix: adultos y adolescentes, seis retos', 'ANTES DE EMPEZAR. Pega el enlace en el chat de la videollamada: ' + URL + '\nForma dos equipos, adultos y adolescentes. Pide que pongan A (adultos) o J (jóvenes) delante de su nombre. Comprueba que se les oye: «¿Desde dónde os conectáis?». Que tengan el móvil a mano para Kahoot.\n\nMINUTO 0 A 4. PARA ABRIR LA CHARLA, sin cambiar de diapositiva.\n' + '\n'.join(t.upper() + '\n' + '\n'.join('- ' + x for x in xs) for t, xs in CHARLA), TINTA, BL)
s.shapes.title.left, s.shapes.title.top, s.shapes.title.height, s.shapes.title.width = I(.6), I(.8), I(1.6), I(11.9); s.shapes.title.text_frame.paragraphs[0].runs[0].font.size = Pt(48)
libre(s, .7, 2.75, 11.5, .7, 'Abre esta página:', 26, BL)
caja(s, .7, 3.4, 11.5, 1, 'seachad.github.io/CURSO_IA_GEMA/mix', BL, 36, neg=True, medio=True).click_action.hyperlink.address = URL
caja(s, .7, 5.3, 3.4, .9, 'Adultos', AM, 26, neg=True, medio=True); caja(s, 4.1, 5.3, 3.4, .9, 'Adolescentes', VE, 26, neg=True, medio=True)
q = qrcode.QRCode(border=2, box_size=12); q.add_data(URL); b = io.BytesIO(); q.make_image().convert('RGB').save(b, 'PNG'); b.seek(0); pic = s.shapes.add_picture(b, I(9.7), I(4.65), I(2.5), I(2.5)); pic._element.nvPicPr.cNvPr.set('descr', 'Código QR de la página del curso')

s = dia('Un equipo manda, el otro vigila', 'MINUTO 4. Los papeles cambian en cada reto. Se vota con Kahoot y lo demás se dice de viva voz. Quien tenga ordenador hace los retos a la vez; quien no, los sigue en pantalla. Lleva el marcador.\nAHORA: deja la presentación, comparte la ventana de Kahoot y lanza el KAHOOT 1. Juega las 6 primeras preguntas y vuelve a la diapositiva 4.')
libre(s, .7, 6.3, 11.9, .7, 'Para votar, ten el móvil a mano: **kahoot.it** y el PIN que saldrá en pantalla. Sin cuenta.', 22)
caja(s, .7, 1.6, 5.8, 1.6, ['**Manda**', 'Decide qué escribimos.'], AM, 24); caja(s, 6.8, 1.6, 5.8, 1.6, ['**Vigila**', 'Busca fallos y avisa.'], VE, 24)
x = .7
for n, t, k in PLAN:
    w = 11.9 * n / 114; caja(s, x, 3.8, w - .05, .95, str(minutos(k)[0]), AM if k[0] == 'r' else SU, 18, neg=True, medio=True).text_frame.margin_left = I(.05); s.shapes[-1].text_frame.margin_right = 0; x += w
libre(s, .7, 4.95, 11.9, 1.6, ['Minuto en que empieza cada parte. En amarillo, los retos: **regalo, timos, banco, análisis, agente y lo tuyo.**', 'Puedes hacerlos a la vez en tu ordenador o seguirlos en pantalla.'], 22)

s = dia('¿Puede o no puede?', mn('puede') + 'Comparte la ventana de Kahoot y lanza el KAHOOT 1. Juega las 6 primeras preguntas, deja Kahoot abierto en la clasificación y vuelve a la diapositiva 4. Si Kahoot falla, usa la diapositiva 20.')
kahoot(s, 'Seis cosas: ¿las hace ya la IA, sí o no?')

def puede(resp):
    s = (dia if resp else reserva)('Ya puede… y todavía no puede' if resp else '¿Puede o no puede?', mn('puede') + ('Vuelves de Kahoot. Repasa rápido y quédate en la nevera: solo sabe lo que le cuentas. Enlaza con el reto 1.\n' if resp else 'Lee una frase cada vez.\n') + '\n'.join(f'- {t}: {r}' for t, _, r in PUEDE))
    for i, (t, si, r) in enumerate(PUEDE):
        caja(s, .7 + (i % 2) * 6.05, 1.65 + (i // 2) * 1.8, 5.85, 1.6, (['**' + ('Sí. ' if si else 'No. ') + '**' + t] if resp else t), (VE if si else AM) if resp else SU, 24, medio=True)

puede(True)

s = dia('La aplicación es donde escribes; el modelo, quien contesta', mn('quien') + 'LLM quiere decir «gran modelo de lenguaje». Cada empresa tiene modelos rápidos y modelos más capaces, casi siempre de pago. No hace falta memorizar: los nombres cambian cada pocas semanas. Comprobado el 29/12/2026.\nDESPUÉS: pasa a la siguiente y vuelve a Kahoot.')
tabla(s, .7, 1.65, 11.9, [2, 2, 3.5, 4.4], [['Aplicación', 'Empresa', 'Modelo gratis', 'Más capaces, de pago']] + [[f'**{a}**', b, c, d] for a, b, c, d, _ in MODELOS], 20, .7)
for i, (a, b, c) in enumerate(OTROS): caja(s, .7 + i * 2.4, 4.9, 2.3, 1.75, [f'**{a}**', b, 'Modelos de varias empresas' if a == 'Copilot' else c.replace('modelos ', '').replace('modelo ', '')], SU, 17)

s = dia('¿De quién es este nombre?', mn('quien') + 'Vuelve a la ventana de Kahoot, en la misma partida, y juega las 6 preguntas que quedan. El equipo de quien gane se lleva un punto. Si Kahoot falla, usa la diapositiva 21.')
kahoot(s, 'Seis nombres de modelos: ¿ChatGPT, Claude o Gemini?', entra='**Vuelve a tu móvil:** seguimos en la misma partida, con el mismo PIN.')
def nombres():
    s = reserva('¿De quién es este nombre?', 'Respuestas: ' + ', '.join(f'{a}: {b}' for a, b in QUIZ) + '.')
    for i, (a, _) in enumerate(QUIZ): caja(s, .7 + (i % 3) * 4.05, 1.8 + (i // 3) * 2.3, 3.8, 2, a, (AM, VE)[i % 2], 38, neg=True, medio=True, al=PP_ALIGN.CENTER)

s = dia('Reto 1: el regalo que sí acierta', mn('r1') + 'Elige un adolescente voluntario: el regalo es para esa persona. Comparte el navegador. Primero sin contexto y nota del 0 al 10. Después, chat nuevo con los datos y nota otra vez. Lo que ha mejorado es lo que le hemos contado.'); roles(s, 'r1')
caja(s, .7, 2.4, 5.8, 2.9, ['**Sin contexto**', 'Edad y nada más.', 'Los adolescentes ponen nota.'], SU, 24); caja(s, 6.8, 2.4, 5.8, 2.9, ['**Con contexto**', 'Cinco datos, un presupuesto y tres preguntas de la IA.', 'Vuelve a poner nota.'], AM, 24)
libre(s, .7, 5.75, 11.9, .8, 'Contexto: todo lo que la IA tiene delante. **Si no se lo cuentas, no lo sabe.**', 24)

s = dia('Reto 2: ¿timo o no?', mn('r2') + 'Comparte la ventana de Kahoot y lanza el KAHOOT 2 (PIN nuevo). Después de cada mensaje, di la señal que lo delata; están en la diapositiva 9. Al acabar, comparte ChatGPT, pega el texto de la web y comparad. Si Kahoot falla, usa la diapositiva 22.'); roles(s, 'r2')
kahoot(s, 'Seis mensajes: timo, fiable o depende. Partida nueva, PIN nuevo.', 2.4)
def timos(resp):
    s = (dia if resp else reserva)('Las señales de cada mensaje' if resp else 'Reto 2: ¿timo o no?', mn('r2') + ('Un punto por cada acierto antes de usar la IA. Recuerda el 017 de INCIBE, gratuito.\n' + '\n'.join(f'{i}. {m[2]}: {m[3]}' for i, m in enumerate(MENSAJES, 1)) if resp else 'Lee cada mensaje. Respuestas: ' + ', '.join(f'{i}. {m[2]}' for i, m in enumerate(MENSAJES, 1))))
    corto = ['«Mamá, este es mi número nuevo. ¿Me haces un bizum de 480 €?»', '«Paquete retenido. Paga 1,79 € antes de 24 h.»', '«Código 482913 para tu compra. No lo compartas.»', '«120 € al día por dar “me gusta”. Alta: 25 €.»', '«Le recordamos su cita con el dentista mañana.»', 'Un amigo: «Te va a llegar un código, ¿me lo pasas?»']
    sen = ['Número nuevo, prisa y dinero', 'El cebo es el importe pequeño', '¿Estabas comprando? Si no, llama al banco', 'Nadie serio te cobra por trabajar', 'Sin enlace, sin datos y sin dinero', 'Le han robado la cuenta']
    for i, m in enumerate(MENSAJES):
        caja(s, .7 + (i % 3) * 4.05, (1.65 if resp else 2.3) + (i // 3) * 2.2, 3.8, 2, [f'**{i+1}. {m[2]}**', sen[i]] if resp else [f'**{i+1}**', corto[i]], ({'Timo': C('FFD9D1'), 'Fiable': VE, 'Depende': AM}[m[2]]) if resp else SU, 20)
    if resp: libre(s, .7, 6.15, 11.9, .8, 'La IA no sabe quién lo envía. Con dinero o códigos, **llama tú al número de siempre.** Ayuda gratis: 017.', 22)

timos(True)

s = dia('Reto 3: ¿adónde se va el dinero?', mn('r3') + 'Pregunta antes: ¿cuántas suscripciones pagáis en casa? Son 97 movimientos inventados. Comparte ChatGPT y pega el primer texto de la web, que ya lleva los datos. Quien pueda, lo hace a la vez. Deja 7 minutos para la primera parte.'); roles(s, 'r3')
nums(s, ['**Caza las suscripciones.** Hay una pagada dos veces y una prueba gratis que dejó de serlo.', '**Clasifica y compara.** Por categoría y por proveedor, 2025 frente a 2026.', '**Comprueba una suma** con la calculadora.'], 2.55, paso=1.15, tam=24)
libre(s, .7, 6.1, 11.9, .8, 'Dos bancos, dos formatos y los mismos tres meses de dos años. Todo inventado.', 20)

s = dia('Se puede ahorrar 275,76 € al año con dos bajas', mn('r3') + f'Destapa por orden: Videomar repetido, EditaFoto y el antivirus anual. Totales de los tres meses: {R["total"]["a"]} € en 2025 y {R["total"]["b"]} € en 2026, un {R["total"]["pct"]} % más. Mercasol 2026: 659,00 €. Los traspasos entre cuentas no son gasto y Ropa Zeta se devolvió.')
tabla(s, .7, 1.6, 6.4, [3.4, 1.4, 1.6], [['Suscripción', 'Al mes', 'Al año']] + [['**Videomar, dos veces**', '2 × 13,99', '335,76'], ['Gimnasio Forma', '34,90', '418,80'], ['Musicazo', '17,99', '215,88'], ['JuegoPass', '12,99', '155,88'], ['**EditaFoto, era gratis**', '8,99', '107,88'], ['**Antivirus, anual**', '', '64,99'], ['NubeFotos', '2,99', '35,88']], 18, .52)
tabla(s, 7.4, 1.6, 5.2, [2.2, 1.4, 1.6], [['Tres meses, en €', '2025', '2026']] + [['Suscripciones' if c['n'] == 'Suscripción' else c['n'], c['a'], c['b']] for c in R['cat']] + [['**Total**', f'**{R["total"]["a"]}**', f'**{R["total"]["b"]}**']], 17, .52)
libre(s, .7, 6.15, 11.9, .8, '**En casa:** copia del extracto, solo fecha, concepto e importe. Sin nombres, sin número de cuenta y nunca las claves.', 20)

s = dia('Pausa: cinco minutos', mn('pausa') + 'Pega otra vez el enlace en el chat. Aprovecha para abrir la aplicación del agente y tener lista la carpeta de prueba recién extraída.', TINTA, BL); t = s.shapes.title; t.left, t.top, t.width, t.height = I(.7), I(3), I(11.9), I(1.2); s.shapes.title.text_frame.paragraphs[0].runs[0].font.size = Pt(54)

s = dia('Reto 4: entiende un análisis', mn('r4') + 'Di primero: esto no sustituye al médico; sirve para entender y preguntar mejor. Solo el informe inventado. Los adultos eligen una conclusión; los adolescentes abren el enlace y buscan la frase.'); roles(s, 'r4')
tabla(s, .7, 2.3, 5.9, [2.5, 1.7, 1.7], [['Prueba (inventada)', 'Resultado', 'Rango'], ['Hemoglobina *', '11,6', '12,1 a 15,1'], ['VCM *', '77', '79 a 95'], ['Ferritina *', '8', '13 a 150'], ['Colesterol LDL *', '131', 'menos de 100'], ['Potasio *', '5,4', '3,7 a 5,2']], 18, .52)
libre(s, .7, 5.55, 5.9, 1, 'Nota del laboratorio: muestra hemolizada.', 18)
caja(s, 6.9, 2.3, 5.7, 3.9, ['**Qué le pide el texto**', 'Sin diagnóstico ni tratamiento.', 'Qué mide cada valor y qué ha cambiado.', '**Fuentes de prestigio, con enlace y frase.**', 'Si no puede abrirla: «sin comprobar».', 'Cinco preguntas para la consulta.', 'Cuándo no esperar.'], AM, 20)

s = dia('Un asterisco no es una enfermedad', mn('r4') + 'Pregunta cuál de los cinco puede ser falso antes de enseñar esto. Potasio: si se rompen glóbulos rojos al sacar la sangre, puede salir más alto; hay que preguntar pronto si se repite. Hemoglobina, VCM y ferritina se miran juntos y se preguntan al médico. ChatGPT tiene un apartado de salud, pero hoy solo en Estados Unidos.')
caja(s, .7, 1.6, 5.8, 1.9, ['**El que puede engañar: potasio**', 'Si la muestra está hemolizada, puede salir más alto. Se pregunta si hay que repetirlo.'], VE, 20)
caja(s, .7, 3.65, 5.8, 1.9, ['**Los que van juntos**', 'Hemoglobina, VCM y ferritina han bajado en un año. Es la primera pregunta para el médico.'], SU, 20)
caja(s, 6.8, 1.6, 5.8, 3.95, ['**Dónde dejar tus informes**', 'El original, en tu ordenador.', 'A la IA, una copia con los datos personales tapados.', 'Una consulta suelta: chat temporal.', 'Para seguir la evolución: un proyecto solo tuyo.', 'Al acabar, borra el chat.'], AM, 20)
libre(s, .7, 5.95, 11.9, .8, 'Decide el médico. Si te encuentras mal, no esperes a la IA. **Urgencias: 112.**', 24)

s = dia('Reto 5: un chat contesta, un agente hace', mn('r5') + 'Enseña primero el chat normal. Escribe una regla que te dicten y lanza el agente. Comparte su ventana y la de la carpeta. Lee el plan y pide SÍ o NO para darle permiso.'); roles(s, 'r5')
caja(s, .7, 2.4, 5.8, 2.6, ['**El chat**', 'Solo ve los nombres de los archivos.', 'Propone un orden. Lo haces tú.'], SU, 24); caja(s, 6.8, 2.4, 5.8, 2.6, ['**El agente**', 'Abre los 19 archivos, enseña un plan y espera permiso.', 'Luego ordena y crea dos documentos.'], AM, 24)
libre(s, .7, 5.4, 11.9, 1.2, ['**Vuestra parte:** dictad una regla y vigilad.', '¿Están los 19? ¿Qué trabajo es el más nuevo? ¿«apuntes (1)» está repetido?'], 22)

s = dia('Los nombres mienten: hay que abrir los archivos', mn('r5') + 'Abre el Excel de fechas que ha creado el agente. Debe tener: ' + '; '.join(carpeta.FECHAS) + '. En casa: ChatGPT para Windows con cuenta gratuita y uso limitado, o Claude con plan de pago y 18 años.')
for i, l in enumerate([['**Documento1 (1)**', 'Sí está repetido.'], ['**apuntes (1)**', 'No lo está: uno es de Biología y otro de Historia.'], ['**trabajo_final**', 'Es más nuevo que el «DEFINITIVO».']]): caja(s, .7 + i * 4.05, 1.6, 3.8, 1.9, l, SU, 21)
libre(s, .7, 3.9, 11.9, .6, '**Tres reglas con cualquier agente**', 24)
for i, l in enumerate(['Dale una copia, no el original.', 'Pídele el plan antes de que toque nada.', 'No le dejes borrar.']): caja(s, .7 + i * 4.05, 4.6, 3.8, 1.4, l, AM, 24, neg=True, medio=True)

s = dia('Reto 6: ahora, lo tuyo', mn('r6') + 'Quien tenga ordenador hace el suyo. Quien solo mira elige qué problema resuelves tú en pantalla. Anima a usar un problema real. Quien se quede en blanco, usa un ejemplo de la web: cada uno lleva una trampa. Avisa cuando queden 4 minutos para pedir la ficha.'); roles(s, 'r6')
for i, c in enumerate(CASOS): caja(s, .7 + (i % 3) * 2.05, 2.4 + (i // 3) * 1.3, 1.95, 1.15, c['nombre'], SU, 17, neg=True, medio=True)
nums(s, ['**Haz el encargo.** Que pregunte antes de trabajar.', '**Busca el error que más duele** y léelo tú en los datos.', '**Llévate tu ficha** para el próximo chat.'], 2.5, 7.1, 5.5, 1.3, 22)

s = dia('La final: Kahoot', 'Usa unos 5 minutos de los 6 que tienes de margen. Si vas tarde, sáltala. Comparte la ventana de Kahoot y lanza el KAHOOT 3 (PIN nuevo). Son 8 preguntas sobre lo que habéis visto. Si Kahoot falla, haz tres de las preguntas a mano alzada. Están en la hoja de ensayo.', TINTA, BL)
caja(s, .7, 1.9, 11.9, 1.5, 'kahoot.it', BL, 60, neg=True, medio=True, al=PP_ALIGN.CENTER)
caja(s, .7, 3.9, 5.95, 1.5, 'Adultos', AM, 34, neg=True, medio=True, al=PP_ALIGN.CENTER); caja(s, 6.65, 3.9, 5.95, 1.5, 'Adolescentes', VE, 34, neg=True, medio=True, al=PP_ALIGN.CENTER)
libre(s, .7, 5.9, 11.9, .8, 'Ocho preguntas sobre lo que habéis visto hoy. El PIN saldrá en pantalla.', 26, BL)

s = dia('Una frase cada uno', mn('cierre') + 'Da la palabra por turnos; si sois muchos, a tres personas. Di el marcador final. Recuerda que los textos para llevar están al final de la web, junto con dos retos extra.', TINTA, BL)
libre(s, .7, 1.7, 5.7, 4, ['¿Qué os ha sorprendido?', '¿Qué error le pillasteis?', '¿Qué vais a usar esta semana?'], 30, BL, True)
for i, l in enumerate([['**Protege los datos**', 'Los tuyos y los de los demás.'], ['**Comprueba lo que cueste deshacer**', 'Pagar, firmar, enviar o entregar.'], ['**Salud, impuestos y leyes**', 'Decide con un profesional.']]): caja(s, 6.8, 1.7 + i * 1.45, 5.8, 1.3, l, (AM, VE, AM)[i], 21, medio=True)
libre(s, .7, 6.35, 11.9, .6, 'Textos para llevar: **seachad.github.io/CURSO_IA_GEMA/mix**', 20, BL)
puede(False); nombres(); timos(False)
P.core_properties.title = 'IA mix'; P.core_properties.author = ''
P.save(RAIZ / 'ia-mix.pptx')
