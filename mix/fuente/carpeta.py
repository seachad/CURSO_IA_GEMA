"""Crea la carpeta desordenada (inventada) del reto 5 y su .zip."""
import io, zipfile
from datetime import datetime
from pathlib import Path
from docx import Document
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from PIL import Image, ImageDraw, ImageFont

def pdf(*l):
    b = io.BytesIO(); c = canvas.Canvas(b, pagesize=A4, invariant=1); y = 780
    for i, x in enumerate(l): c.setFont('Helvetica-Bold' if not i else 'Helvetica', 18 if not i else 12); c.drawString(60, y, x); y -= 34 if not i else 22
    c.save(); return b.getvalue()
def doc(t, *l):
    d = Document(); d.add_heading(t, 1); [d.add_paragraph(x) for x in l]
    d.core_properties.created = d.core_properties.modified = datetime(2026, 12, 20); d.core_properties.author = 'Ejemplo'
    b = io.BytesIO(); d.save(b); return b.getvalue()
def fuente():
    for f in ('/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf', 'cour.ttf', 'Courier New.ttf'):
        try: return ImageFont.truetype(f, 32)
        except OSError: pass
    return ImageFont.load_default(32)
def img(*l):
    im = Image.new('RGB', (900, 90 + 56 * len(l)), 'white'); g = ImageDraw.Draw(im); f = fuente()
    for i, x in enumerate(l): g.text((50, 45 + 56 * i), x, fill='black', font=f)
    b = io.BytesIO(); im.save(b, 'PNG'); return b.getvalue()
txt = lambda *l: ('\ufeff' + '\r\n'.join(l) + '\r\n').encode()

luz = pdf('LUZ CLARA - Factura (inventada)', 'Fecha de la factura: 20/12/2026', 'Periodo: noviembre de 2026', 'Importe: 74,30 €', 'Se cobra en cuenta el 09/01/2027')
# nombre actual: (contenido, carpeta, qué es, fecha que hay que apuntar)
F = {
 'Documento1.pdf': (luz, 'Casa', 'Factura de la luz de noviembre', '09/01/2027: cobro de 74,30 €'),
 'Documento1 (1).pdf': (luz, 'Repetidos', 'La misma factura, repetida de verdad', ''),
 'scan0007.pdf': (pdf('GIMNASIO FORMA - Contrato (inventado)', 'Fecha del contrato: 01/02/2026. Dura 12 meses y se renueva solo.', 'Cuota: 34,90 € al mes', 'Para no renovar hay que avisar por escrito antes del 02/01/2027'), 'Casa', 'Contrato del gimnasio', '02/01/2027: último día para avisar'),
 'seguro_coche.pdf': (pdf('SEGURO DEL COCHE - Aviso de renovación (inventado)', 'Fecha: 15/12/2026', 'Se renueva el 20/02/2027', 'Precio nuevo: 412,00 €. Precio anterior: 365,00 €'), 'Casa', 'Renovación del seguro del coche', '20/02/2027: se renueva por 412 €'),
 'IMG_2041.png': (img('ELECTRO HOGAR (inventado)', 'Ticket de compra   03/03/2026', 'Lavadora 8 kg        389,00 €', 'Guarde este ticket: garantia'), 'Casa', 'Foto del ticket de la lavadora. Hace falta para la garantía', ''),
 'factura_dentista.pdf': (pdf('CLINICA DENTAL (inventada)', 'Factura del 12/11/2026', 'Revisión y limpieza', 'Importe: 60,00 €. Pagado'), 'Casa', 'Factura del dentista, pagada', ''),
 'notas.txt': (txt('Cosas pendientes de casa', '- ITV del coche: 15/01/2027 a las 10:00', '- Comprar pilas para el termostato'), 'Casa', 'Tareas de casa', '15/01/2027: ITV a las 10:00'),
 'gastos nov.csv': (txt('fecha;concepto;importe', '05/11/2026;Gimnasio Forma;34,90', '08/11/2026;Mercasol;103,45', '12/11/2026;Dentista;60,00', '21/11/2026;Mercasol;90,30'), 'Casa', 'Gastos de noviembre. Suman 288,65 €', ''),
 'receta croquetas.txt': (txt('Croquetas de la abuela', 'Leche, 1 litro. Harina, 100 g. Mantequilla, 100 g. Jamón, 150 g.', 'La masa reposa toda la noche en la nevera.'), 'Casa', 'Receta', ''),
 'sin título.docx': (doc('Reclamación por la lavadora (inventada)', 'Fecha: 14/11/2026', 'La lavadora comprada el 03/03/2026 por 389 € no centrifuga desde el 10/11/2026.', 'Pido que la reparen gratis, porque está en garantía.'), 'Casa', 'Carta para reclamar por la lavadora', ''),
 'apuntes.txt': (txt('BIOLOGÍA. Tema 5: mitosis y meiosis', 'Mitosis: una división, 2 células hijas iguales.', 'Meiosis: dos divisiones, 4 células con la mitad de cromosomas.'), 'Clase', 'Apuntes de Biología', ''),
 'apuntes (1).txt': (txt('HISTORIA. Tema 4: la llegada del tren', 'Primera línea de la península: Barcelona a Mataró, 1848.', 'El tren cambió los horarios, el comercio y los viajes.'), 'Clase', 'Apuntes de Historia. Parece repetido y no lo es', ''),
 'trabajo_final.docx': (doc('El tren y mi ciudad', 'Versión del 18/12/2026. Completa, con las tres fuentes.', 'Entrega: 22/01/2027', 'Introducción. Antes del tren, viajar a la capital llevaba dos días.', 'Fuentes: archivo municipal, periódico local de la época y libro de texto.'), 'Clase', 'Trabajo de Historia. Es la versión más nueva', '22/01/2027: entrega'),
 'trabajo_final_DEFINITIVO.docx': (doc('El tren y mi ciudad', 'Versión del 10/12/2026. Faltan las fuentes.', 'Entrega: 22/01/2027', 'Introducción. Pendiente de escribir.'), 'Clase', 'El mismo trabajo, pero una versión más antigua', ''),
 'horario.csv': (txt('hora;lunes;martes;miércoles;jueves;viernes', '8:30;Mates;Historia;Biología;Mates;Inglés', '9:30;Inglés;Biología;Mates;Historia;Lengua'), 'Clase', 'Horario del curso', ''),
 'fechas.txt': (txt('EXÁMENES DE ENERO', 'Biología: 19/01/2027', 'Mates: 21/01/2027'), 'Clase', 'Fechas de exámenes', '19/01/2027 y 21/01/2027: exámenes'),
 'autorizacion.pdf': (pdf('INSTITUTO - Autorización (inventada)', 'Excursión al museo de la ciencia: 27/01/2027', 'Entregar firmada antes del 13/01/2027', 'Precio: 12,00 €'), 'Clase', 'Autorización de la excursión, sin firmar', '13/01/2027: entregar firmada'),
 'cv.docx': (doc('Currículum (inventado)', '17 años. Busco trabajo de verano.', 'Inglés B2. Monitor voluntario en un campamento.'), 'Clase', 'Currículum para un trabajo de verano', ''),
 'captura.png': (img('ENTRADA (inventada)', 'Concierto en la plaza', '30/01/2027   21:00', 'Fila 12, asiento 8'), 'Por revisar', 'Entrada de un concierto. No es de casa ni de clase: que pregunte', '30/01/2027: concierto a las 21:00'),
}
FECHAS = sorted((v[3] for v in F.values() if v[3]), key=lambda s: (s[6:10], s[3:5], s[:2]))
def crear(destino):
    with zipfile.ZipFile(destino, 'w', zipfile.ZIP_DEFLATED) as z:
        for n, v in F.items():
            i = zipfile.ZipInfo('carpeta-desordenada/' + n, (2026, 12, 29, 10, 0, 0)); i.flag_bits |= 0x800; i.compress_type = zipfile.ZIP_DEFLATED; z.writestr(i, v[0])
if __name__ == '__main__':
    crear(Path(__file__).parent.parent / 'datos' / 'carpeta-desordenada.zip'); print(len(F), FECHAS)
