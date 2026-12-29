const $ = id => document.getElementById(id);
const todos = s => [...document.querySelectorAll(s)];
const guardar = (k, v) => { try { localStorage.setItem('mix-' + k, v); } catch {} };
const leer = k => { try { return localStorage.getItem('mix-' + k); } catch { return null; } };

for (const caja of todos('.copia')) {
  const b = document.createElement('button'); b.type = 'button'; b.textContent = 'Copiar'; caja.prepend(b);
  b.onclick = async () => {
    const pre = caja.querySelector('pre');
    try { await navigator.clipboard.writeText(pre.textContent); b.textContent = 'Copiado'; }
    catch { getSelection().selectAllChildren(pre); b.textContent = 'Pulsa Ctrl+C'; }
    clearTimeout(b.reloj); b.reloj = setTimeout(() => { b.textContent = 'Copiar'; }, 3000);
  };
}
// Respuestas escondidas
for (const b of todos('[data-abre]')) b.onclick = () => { const s = b.parentElement.querySelector('.sol'); s.hidden = !s.hidden; b.setAttribute('aria-expanded', !s.hidden); };
for (const b of todos('.quiz button')) b.onclick = () => { b.textContent = b.dataset.r; };
// Votos del reto 3
for (const b of todos('.votos button')) b.onclick = () => { b.parentElement.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b)); };
// Textos con huecos: cada campo rellena los suyos
for (const f of todos('[data-form]')) {
  const pres = todos(`pre[data-de="${f.dataset.form}"]`); pres.forEach(p => { p.molde = p.textContent; });
  const pinta = () => pres.forEach(p => { p.textContent = p.molde.replace(/\{(\w+)\}/g, (m, k) => { const c = f.querySelector(`[name=${k}]`); return c ? c.value.trim() || c.dataset.hueco : m; }); });
  f.oninput = pinta; f.onchange = pinta; pinta();
}
// Casillas guardadas. Van antes del reto 6, que lee una de ellas
for (const c of todos('.hecho input')) { c.checked = leer(c.id) === '1'; c.onchange = () => guardar(c.id, c.checked ? '1' : '0'); }
// Reto 6
if (window.CASOS) {
  const caso = id => { const c = CASOS.find(x => x.id === id) || CASOS[0]; $('caso-' + c.id).checked = true; guardar('caso', c.id);
    const propio = $('propio').checked; $('necesitas').textContent = c.prepara;
    $('p6').textContent = MOLDE6.replace('{n3}', () => c.n3).replace('{datos}', () => propio ? '[escribe aquí tus datos, sin nombres ni datos privados]' : c.ejemplo); };
  $('casos').onchange = e => caso(e.target.name === 'caso' ? e.target.value : document.querySelector('[name=caso]:checked').value);
  caso(leer('caso'));
}
