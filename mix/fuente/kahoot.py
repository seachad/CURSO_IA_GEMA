"""python3 kahoot.py: genera ../kahoot/*.xlsx con el formato de la plantilla de Kahoot (pip install openpyxl)"""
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
KAHOOTS = [('1-inicio', 'IA mix 1: ¿puede o no puede?', K1), ('2-timos', 'IA mix 2: ¿timo o no?', K2), ('3-final', 'IA mix 3: la final', K3)]

def genera():
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    D = Path(__file__).resolve().parent.parent / 'kahoot'; D.mkdir(exist_ok=True)
    for nombre, titulo, ps in KAHOOTS:
        wb = Workbook(); w = wb.active; w.title = 'Sheet1'
        for f, t in [(2, 'Quiz template'), (3, 'Add questions, at least two answer alternatives, time limit and choose correct answers (at least one). Have fun creating your awesome quiz!'),
          (4, 'Remember: questions have a limit of 120 characters and answers can have 75 characters max. Text will turn red in Excel or Google Docs if you exceed this limit. If several answers are correct, separate them with a comma.'),
          (5, "See an example question below (don't forget to overwrite this with your first question!)"), (6, "And remember,  if you're not using Excel you need to export to .xlsx format before you upload to Kahoot!")]: w.cell(f, 2, t)
        cab = ['Question - max 120 characters'] + [f'Answer {i} - max 75 characters' for i in range(1, 5)] + ['Time limit (sec) – 5, 10, 20, 30, 60, 90, 120, or 240 secs', 'Correct answer(s) - choose at least one']
        for j, c in enumerate(cab, 2):
            x = w.cell(8, j, c); x.font = Font(bold=True); x.fill = PatternFill('solid', fgColor='DFE3F5'); x.alignment = Alignment(wrap_text=True)
        for i, (q, rs, ok, s) in enumerate(ps, 1):
            assert len(q) <= 120 and all(len(r) <= 60 for r in rs) and s in (5, 10, 20, 30, 60, 120), (len(q), q)
            for j, v in enumerate([i, q, *rs, *[None] * (4 - len(rs)), s, ok], 1): w.cell(8 + i, j, v)
        for c, a in zip('ABCDEFGH', (5, 70, 26, 26, 26, 26, 18, 18)): w.column_dimensions[c].width = a
        wb.save(D / f'{nombre}.xlsx')
if __name__ == '__main__': genera(); print([len(k[2]) for k in KAHOOTS])
