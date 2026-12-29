"""python3 kahoot.py: genera ../kahoot/: un PDF por kahoot, para «PDF to kahoot», y un .xlsx con la plantilla de Kahoot (pip install openpyxl reportlab)"""
from pathlib import Path
from textos import PUEDE, QUIZ, MENSAJES
SN, TFD, IAS = ['Sí', 'No'], ['Timo', 'Fiable', 'Depende'], ['ChatGPT', 'Claude', 'Gemini']
CORTOS = ['WhatsApp: «Mamá, este es mi número nuevo. ¿Me haces un bizum de 480 €? Es urgente».', 'SMS: «Paquete retenido en aduanas. Paga 1,79 € antes de 24 h en este enlace».',
 'SMS del banco: «Código 482913 para tu compra de 64,90 €. No lo compartas. Si no has sido tú, llama».', '«Trabaja en casa: 120 € al día por dar “me gusta”. Solo pedimos 25 € de alta».',
 'SMS del dentista: «Le recordamos su cita de mañana a las 17:30. Si no puede venir, llame».', 'Instagram, un amigo: «He perdido mi cuenta. Te va a llegar un código, ¿me lo pasas? Rápido».']
# (pregunta, respuestas, número de la correcta, segundos)
K1 = [(f'¿Puede hacerlo ya la IA? {t}', SN, 1 if s else 2, 20) for t, s, _ in PUEDE] + [(f'¿De qué aplicación es el modelo {a}?', IAS, IAS.index(b) + 1, 20) for a, b in QUIZ]
K2 = [(q, TFD, TFD.index(m[2]) + 1, 30) for q, m in zip(CORTOS, MENSAJES)]
K3 = [('Reto del banco: ¿qué suscripción se pagaba dos veces?', ['Gimnasio Forma', 'Musicazo', 'Videomar', 'NubeFotos'], 3, 20),
 ('¿Qué era EditaFoto antes de cobrar cada mes?', ['Una prueba gratis', 'Un regalo del banco', 'Un seguro', 'Una compra repetida'], 1, 20),
 ('En un análisis, ¿qué significa un asterisco?', ['Que tienes una enfermedad', 'Que el valor está fuera del rango', 'Que hay que medicarse', 'Que falta un dato'], 2, 20),
 ('¿Qué valor podía salir alto por un problema con la muestra?', ['Ferritina', 'Hemoglobina', 'Colesterol', 'Potasio'], 4, 20),
 ('En la carpeta, ¿qué trabajo era el más nuevo?', ['trabajo_final', 'trabajo_final_DEFINITIVO'], 1, 20),
 ('¿Qué le pides a un agente antes de que toque tus archivos?', ['Que borre lo repetido', 'Que vaya rápido', 'Que te enseñe el plan', 'Tu contraseña'], 3, 20),
 ('La IA te da un dato con total seguridad. ¿Qué haces?', ['Me lo creo', 'Lo compruebo en otra fuente', 'Le pregunto si está segura', 'Lo comparto'], 2, 20),
 ('¿Qué teléfono gratuito ayuda si dudas de un mensaje?', ['112', '016', '017', '010'], 3, 20)]
K4 = [('Le preguntas algo a la IA y no le das datos. ¿Qué sale?', ['Una respuesta para cualquiera', 'Una respuesta a tu medida', 'Un error', 'Nada'], 1, 20),
 ('¿Qué es el contexto?', ['El idioma en que escribes', 'La marca de la IA', 'Todo lo que la IA tiene delante', 'El precio del plan'], 3, 20),
 ('¿Para qué sirve un proyecto?', ['Para que la IA vaya más rápido', 'Para no empezar de cero en un tema', 'Para no tener que comprobar', 'Para pagar menos'], 2, 20),
 ('¿Qué conviene pedirle antes de un encargo grande?', ['Que escriba más', 'Que no pregunte', 'Que conteste rápido', 'Que te haga preguntas'], 4, 20),
 ('¿Qué debe saber la segunda IA de la primera conversación?', ['Nada', 'Todo', 'Solo el final', 'Tu contraseña'], 1, 20),
 ('¿Qué compruebas tú siempre?', ['La ortografía', 'Lo que más cuesta deshacer', 'Lo que ya sabías', 'El saludo'], 2, 20),
 ('Antes de subir un documento, ¿qué haces?', ['Lo traduzco', 'Le cambio el nombre', 'Tacho los datos personales', 'Lo imprimo'], 3, 20)]
K5 = [('¿Qué suscripción empezó como una prueba gratis?', ['Musicazo', 'EditaFoto', 'JuegoPass', 'NubeApuntes'], 2, 20),
 ('Acabas de activar una prueba gratis. ¿Qué haces?', ['Apuntar el día en que acaba', 'Olvidarme', 'Activar otra', 'Borrar la aplicación'], 1, 20),
 ('Pasar dinero de la tarjeta al monedero del juego, ¿es un gasto?', ['Sí', 'No'], 2, 20),
 K3[4], K3[5],
 ('¿Qué le das a un agente para que trabaje?', ['La carpeta original', 'Todo el ordenador', 'Una copia', 'Tus contraseñas'], 3, 20), K3[6], K3[7]]
K6 = [('¿Qué hace un modelo de IA por dentro?', ['Busca en una lista de respuestas', 'Adivina el siguiente trocito de texto', 'Llama a una persona', 'Copia una web'], 2, 20),
 ('¿Qué es un token?', ['Una moneda del juego', 'Una contraseña', 'Un trocito de texto', 'Un tipo de juego'], 3, 20),
 ('El contexto se llena. ¿Qué puede pasar?', ['Que la IA olvide cosas', 'Que el ordenador se apague', 'Que la IA aprenda más', 'Que el juego vaya más rápido'], 1, 20),
 ('El chat ya se lía. ¿Qué haces?', ['Escribir en mayúsculas', 'Repetir lo mismo', 'Cambiar de ordenador', 'Pasar el relevo a un chat nuevo'], 4, 20),
 ('¿Qué es la API?', ['Un juego', 'La IA para programas, y se paga por uso', 'Un archivo .md', 'La versión gratis del chat'], 2, 20),
 ('¿Qué es una skill?', ['Una receta guardada para una tarea', 'Un nivel del juego', 'Un plan de pago', 'Un tipo de token'], 1, 20),
 ('Tu juego falla. ¿Qué le escribes a la IA?', ['«No va»', '«Hazlo bien»', 'Qué esperaba y qué pasa', 'Nada, empiezo otro'], 3, 20)]
K7 = [('¿Quién piensa los pasos y no programa?', ['planner', 'planner_critic', 'programmer', 'tester'], 1, 20),
 ('¿Quién busca fallos en el plan?', ['planner', 'tester', 'programmer', 'planner_critic'], 4, 20),
 ('¿Quién es el único que toca el código?', ['tester', 'programmer', 'planner', 'Todos'], 2, 20),
 ('El tester encuentra un fallo. ¿Qué hace?', ['Lo arregla', 'Lo borra', 'Lo apunta y no arregla nada', 'Empieza otro juego'], 3, 20),
 ('¿Para qué sirve proyecto.md?', ['Para que todas las IAs compartan memoria', 'Para jugar', 'Para elegir el modelo', 'Para pagar menos'], 1, 20),
 ('Dos IAs dan versiones distintas de proyecto.md. ¿Quién decide?', ['La más rápida', 'La última', 'Tú', 'El tester'], 3, 20)]
KAHOOTS = [('1-inicio', 'IA mix 1: ¿puede o no puede?', K1), ('2-timos', 'IA mix 2: ¿timo o no?', K2), ('3-final', 'IA mix 3: la final', K3)]
OTROS_K = [('4-dia-a-dia', 'Día a día, sesión 1: repaso', K4), ('5-paga-y-agente', 'Adolescentes, sesión 2: la final', K5), ('6-essentials-1', 'IA Essentials 1: repaso', K6), ('7-essentials-2', 'IA Essentials 2: el equipo', K7)]

def genera():
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    D = Path(__file__).resolve().parent.parent / 'kahoot'; D.mkdir(exist_ok=True)
    for nombre, titulo, ps in KAHOOTS + OTROS_K:
        wb = Workbook(); w = wb.active; w.title = 'Sheet1'
        for f, t in [(2, 'Quiz template (download the file to use it)'), (3, 'Add questions, at least two answer alternatives, time limit and choose correct answers (at least one). Have fun creating your awesome quiz!'),
          (4, 'Remember: questions have a limit of 120 characters and answers can have 75 characters max. Text will turn red in Excel or Google Docs if you exceed this limit. If several answers are correct, separate them with a comma.'),
          (5, "See an example question below (don't forget to overwrite this with your first question!)"), (6, "And remember,  if you're not using Excel you need to export to .xlsx format before you upload to Kahoot!")]: w.cell(f, 2, t)
        cab = ['Question - 120 max length'] + [f'Answer {i} - 75 max length' for i in range(1, 5)] + ['Time limit', 'Correct answer(s)']
        for j, c in enumerate(cab, 2):
            x = w.cell(8, j, c); x.font = Font(bold=True); x.fill = PatternFill('solid', fgColor='DFE3F5'); x.alignment = Alignment(wrap_text=True)
        for i, (q, rs, ok, s) in enumerate(ps, 1):
            assert len(q) <= 120 and all(len(r) <= 60 for r in rs) and s in (5, 10, 20, 30, 60, 120), (len(q), q)
            for j, v in enumerate([i, q, *rs, *[None] * (4 - len(rs)), s, ok], 1): w.cell(8 + i, j, v)
        for c, a in zip('ABCDEFGH', (5, 70, 26, 26, 26, 26, 18, 18)): w.column_dimensions[c].width = a
        wb.save(D / f'{nombre}.xlsx')
def pdfs():
    from html import escape
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle as E
    from reportlab.platypus import SimpleDocTemplate, Paragraph, KeepTogether, Spacer
    D = Path(__file__).resolve().parent.parent / 'kahoot'
    T, N, B = E('t', fontName='Helvetica-Bold', fontSize=18, leading=24, spaceAfter=8), E('n', fontName='Helvetica', fontSize=12, leading=17), E('b', fontName='Helvetica-Bold', fontSize=12, leading=17)
    for nombre, titulo, ps in KAHOOTS + OTROS_K:
        c = [Paragraph(escape(titulo), T), Paragraph(f'Son {len(ps)} preguntas ya escritas, con una sola respuesta correcta. Úsalas tal cual, en este orden, sin cambiarlas ni añadir otras.', N), Spacer(1, 12)]
        for i, (q, rs, ok, s) in enumerate(ps, 1):
            c.append(KeepTogether([Paragraph(f'{i}. {escape(q)}', B)] + [Paragraph(f'{"ABCD"[j]}) {escape(r)}', N) for j, r in enumerate(rs)] + [Paragraph(f'Respuesta correcta: {"ABCD"[ok - 1]}) {escape(rs[ok - 1])}. Tiempo: {s} segundos.', N), Spacer(1, 12)]))
        SimpleDocTemplate(str(D / f'{nombre}.pdf'), pagesize=A4, title=titulo, author='', invariant=1).build(c)
if __name__ == '__main__': genera(); pdfs(); print([len(k[2]) for k in KAHOOTS + OTROS_K])
