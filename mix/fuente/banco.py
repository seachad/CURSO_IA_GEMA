"""Crea los extractos inventados del reto 4 y calcula las respuestas correctas."""
from collections import defaultdict
from decimal import Decimal as D
from pathlib import Path

A, B = [], []  # (fecha ISO, concepto, importe, proveedor, categoría)
def a(f, c, i, p, k): A.append((f, c, D(i), p, k))
def b(f, c, i, p, k): B.append((f, c, D(i), p, k))

for y in (2025, 2026):
    n = y == 2026
    for j, m in enumerate(('09', '10', '11')):
        f = lambda d: f'{y}-{m}-{d:02d}'
        # Banco Norte
        a(f(1), 'NOMINA', '1950.00' if n else '1890.00', 'Nómina', 'Ingreso')
        a(f(2), 'TRASPASO A CAJA SUR', '-400.00', 'Traspaso', 'Traspaso')
        a(f(3), 'RECIBO VIDEOMAR', '-13.99' if n else '-9.99', 'Videomar', 'Suscripción')
        a(f(5), 'RECIBO GIMNASIO FORMA', '-34.90', 'Gimnasio Forma', 'Suscripción')
        a(f(6), 'RECIBO MUSICAZO FAMILIAR', '-17.99' if n else '-14.99', 'Musicazo', 'Suscripción')
        a(f(9), 'RECIBO LUZ CLARA', [['-58.20', '-54.10', '-66.70'], ['-61.40', '-59.30', '-74.30']][n][j], 'Luz Clara', 'Recibos')
        a(f(12), 'RECIBO MOVIL HOLA', '-32.00' if n else '-29.00', 'Móvil Hola', 'Recibos')
        if m == '10': a(f(18), 'ESCUDO ANTIVIRUS RENOV', '-64.99' if n else '-49.99', 'Escudo Antivirus', 'Suscripción')
        a(f(8), 'COMPRA SUPER MERCASOL', [['-82.35', '-76.90', '-91.25'], ['-94.60', '-88.15', '-103.45']][n][j], 'Mercasol', 'Supermercado')
        a(f(21), 'COMPRA SUPER MERCASOL', [['-71.40', '-85.10', '-79.00'], ['-86.20', '-97.30', '-90.30']][n][j], 'Mercasol', 'Supermercado')
        # Caja Sur
        b(f(2), 'TRANSF RECIBIDA BANCO NORTE', '400.00', 'Traspaso', 'Traspaso')
        b(f(4), 'NUBEFOTOS 200GB', '-2.99', 'NubeFotos', 'Suscripción')
        if n:
            b(f(7), 'VIDEOMAR.TV ONLINE', '-13.99', 'Videomar', 'Suscripción')
            b(f(10), 'JUEGOPASS MENSUAL', '-12.99', 'JuegoPass', 'Suscripción')
            b(f(15), 'EDITAFOTO PRUEBA' if j == 0 else 'EDITAFOTO PRO', '0.00' if j == 0 else '-8.99', 'EditaFoto', 'Suscripción')
        b(f(13), 'MERCASOL TARJ', [['-24.60', '-31.20', '-27.70'], ['-33.10', '-29.80', '-36.10']][n][j], 'Mercasol', 'Supermercado')
        b(f(17), 'GASOLINERA RUTA', [['-50.00', '-45.00', '-50.00'], ['-55.00', '-50.00', '-55.00']][n][j], 'Gasolinera Ruta', 'Transporte')
        b(f(24), 'PIZZERIA LA ESQUINA', [['-38.50', '-42.00', '-36.50'], ['-47.00', '-51.50', '-45.50']][n][j], 'La Esquina', 'Restaurantes')
        if n and m == '11':
            b(f(19), 'ROPA ZETA', '-45.00', 'Ropa Zeta', 'Ropa')
            b(f(26), 'DEVOLUCION ROPA ZETA', '45.00', 'Ropa Zeta', 'Ropa')
A.sort(key=lambda r: r[0]); B.sort(key=lambda r: r[0])

es = lambda x: f'{abs(x):.2f}'.replace('.', ',')
def dm(f): y, m, d = f.split('-'); return f'{d}/{m}/{y}'
csvA = 'Fecha;Concepto;Importe\n' + '\n'.join(f'{dm(f)};{c};{"-" if i < 0 else ""}{es(i)}' for f, c, i, *_ in A)
csvB = 'fecha_operacion;descripcion;cargo;abono\n' + '\n'.join(f'{f};{c};{es(i) if i <= 0 else ""};{es(i) if i > 0 else ""}' for f, c, i, *_ in B)
junto = f'BANCO NORTE (inventado)\n{csvA}\n\nCAJA SUR (inventado)\n{csvB}'

gasto = {2025: defaultdict(D), 2026: defaultdict(D)}; cat = {2025: defaultdict(D), 2026: defaultdict(D)}; kind = {}
for f, c, i, p, k in A + B:
    if k in ('Ingreso', 'Traspaso'): continue
    gasto[int(f[:4])][p] -= i; cat[int(f[:4])][k] -= i; kind[p] = k
filas = lambda d: [dict(n=p, k=kind.get(p, ''), a=es(d[2025][p]), b=es(d[2026][p]), dif=('+' if d[2026][p] >= d[2025][p] else '-') + es(d[2026][p] - d[2025][p]), ma=es(d[2025][p] / 3), mb=es(d[2026][p] / 3))
                   for p in sorted(d[2026], key=lambda p: -d[2026][p])]
tot = {y: sum(cat[y].values()) for y in cat}
R = dict(nA=len(A), nB=len(B), prov=[x for x in filas(gasto) if x['b'] != '0,00'], cat=[x for x in filas(cat) if x['b'] != '0,00'],
         total=dict(a=es(tot[2025]), b=es(tot[2026]), dif=es(tot[2026] - tot[2025]), pct=str(round((tot[2026] / tot[2025] - 1) * 100)), ma=es(tot[2025]/3), mb=es(tot[2026]/3)))

# Versión para adolescentes: una tarjeta y un monedero, tres meses
_T, _M = [], []
for j, m in enumerate(('09', '10', '11')):
    _T += [(f'01/{m}/2026', 'PAGA', '60.00'), (f'04/{m}/2026', 'MUSICAZO ESTUDIANTE', '-5.99'), (f'10/{m}/2026', 'JUEGOPASS MENSUAL', '-12.99'),
           (f'14/{m}/2026', 'BURGER PLAZA', ['-9.50', '-11.20', '-10.40'][j]), (f'15/{m}/2026', 'EDITAFOTO PRUEBA' if not j else 'EDITAFOTO PRO', '0.00' if not j else '-8.99'), (f'20/{m}/2026', 'RECARGA MONEDERO', '-15.00')]
    _M += [(f'20/{m}/2026', 'RECARGA DESDE TARJETA', '15.00'), (f'22/{m}/2026', 'SKIN DRAGON', ['-4.99', '-9.99', '-7.99'][j])]
_T += [('07/10/2026', 'NUBEAPUNTES PLAN ANUAL', '-19.99'), ('21/11/2026', 'CAMISETA ZETA', '-18.00'), ('27/11/2026', 'DEVOLUCION CAMISETA ZETA', '18.00')]
_o = lambda r: (r[0][3:5], r[0][:2])
_T.sort(key=_o); _M.sort(key=_o)
_f = lambda L: 'Fecha;Concepto;Importe\n' + '\n'.join(f'{a};{b};{"-" if D(c) < 0 else ""}{es(D(c))}' for a, b, c in L)
junto_joven = 'TARJETA (inventada)\n' + _f(_T) + '\n\nMONEDERO DEL JUEGO (inventado)\n' + _f(_M)
_g = lambda *k: -sum(D(c) for _, b, c in _T + _M if any(x in b for x in k))
JOVEN = dict(nT=len(_T), nM=len(_M), subs=es(_g('MUSICAZO', 'JUEGOPASS', 'EDITAFOTO', 'NUBEAPUNTES')), comida=es(_g('BURGER')), skins=es(_g('SKIN')), total=es(_g('MUSICAZO', 'JUEGOPASS', 'EDITAFOTO', 'NUBEAPUNTES', 'BURGER', 'SKIN', 'CAMISETA')),
             anual=es((D('5.99') + D('12.99') + D('8.99')) * 12 + D('19.99')))
if __name__ == '__main__':
    import json
    d = Path(__file__).parent.parent / 'datos'
    for n, t in (('banco-norte.csv', csvA), ('caja-sur.csv', csvB), ('dos-bancos.txt', junto)): (d / n).write_text(t + '\n', encoding='utf-8-sig')
    print(json.dumps(R, ensure_ascii=False, indent=0)); print(len(junto)); print(junto[:500]); print(csvB[:400])
