// Funciones que comparten los dos cursos. Los textos están en el bloque CURSO de cada página.
const $ = id => document.getElementById(id);
const guardar = (k, v) => { try { localStorage.setItem('dia-' + CURSO.id + k, v); } catch {} };
const leer = k => { try { return localStorage.getItem('dia-' + CURSO.id + k); } catch { return null; } };

// Demostración: cada casilla añade un dato y cambia la respuesta
const casillas = [...document.querySelectorAll('.demo input')];
function demo() { $('respuesta').textContent = CURSO.demo[casillas.map(c => +c.checked).join('')]; }
casillas.forEach(c => c.onchange = demo); demo();

// Plan de la hora
let m = 0;
$('tiempos').innerHTML = CURSO.tiempos.map(([min, nombre, id]) => {
  const t = `<li style="--m:${min}"><a href="#${id}"><b>${m} a ${m + min}</b>${nombre}</a></li>`; m += min; return t;
}).join('');

// Botones de copiar
for (const caja of document.querySelectorAll('.copia')) {
  const b = document.createElement('button'); b.type = 'button'; b.textContent = 'Copiar'; caja.prepend(b);
  b.onclick = async () => {
    const pre = caja.querySelector('pre');
    try { await navigator.clipboard.writeText(pre.textContent); b.textContent = 'Copiado'; }
    catch { getSelection().selectAllChildren(pre); b.textContent = 'Pulsa Ctrl+C'; }
    clearTimeout(b.reloj); b.reloj = setTimeout(() => { b.textContent = 'Copiar'; }, 3000);
  };
}

// Problema elegido: rellena todos los textos de la página
let caso;
function elegir(id) {
  caso = CURSO.casos.find(c => c.id === id) || CURSO.casos[0];
  $('caso-' + caso.id).checked = true; guardar('caso', caso.id);
  document.querySelectorAll('[data-c]').forEach(e => { e.textContent = caso[e.dataset.c]; });
  document.querySelectorAll('[data-p]').forEach(e => {
    e.textContent = CURSO.plantillas[e.dataset.p].replace(/\{(\w+)\}/g, (_, k) => caso[k]);
  });
  $('trampa').open = false;
}
$('casos').insertAdjacentHTML('beforeend', CURSO.casos.map(c =>
  `<label><input type="radio" name="caso" id="caso-${c.id}" value="${c.id}"><span><b>${c.nombre}</b>${c.corto}</span></label>`).join(''));
$('casos').onchange = e => elegir(e.target.value);
elegir(leer('caso'));
$('bajar').onclick = () => {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob(['\ufeff' + caso.ejemplo], { type: 'text/plain;charset=utf-8' }));
  a.download = 'datos-' + caso.id + '.txt'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
};

// ChatGPT o Claude (solo en el curso de adultos)
const botones = [...document.querySelectorAll('.elige button')];
function usar(ia) {
  document.querySelectorAll('[data-ia]').forEach(e => { e.hidden = e.dataset.ia !== ia; });
  botones.forEach(b => b.setAttribute('aria-pressed', b.value === ia)); guardar('ia', ia);
}
if (botones.length) { botones.forEach(b => b.onclick = () => usar(b.value)); usar(leer('ia') === 'claude' ? 'claude' : 'chatgpt'); }
