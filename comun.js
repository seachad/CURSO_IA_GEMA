// Funciones que comparten las dos páginas
const $ = id => document.getElementById(id);

// Guarda lo que se escribe en un cuadro para que no se pierda al recargar
function recordar(cuadro, clave) {
  try { cuadro.value = localStorage.getItem(clave) || cuadro.value; } catch {}
  cuadro.oninput = () => { try { localStorage.setItem(clave, cuadro.value); } catch {} };
}
function bajar(texto, nombre, tipo) {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([texto], { type: tipo + ';charset=utf-8' }));
  a.download = nombre; a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 5000);
}
// Si se copió el mensaje entero, se queda solo con el HTML
function soloHtml(t) {
  const m = t.match(/<!doctype html[\s\S]*<\/html>/i) || t.match(/<html[\s\S]*<\/html>/i);
  return m ? m[0] : t.trim();
}
function avisarEn(boton, texto) {
  boton.dataset.antes ??= boton.textContent;
  boton.textContent = texto;
  clearTimeout(boton.reloj);
  boton.reloj = setTimeout(() => { boton.textContent = boton.dataset.antes; }, 3000);
}
for (const caja of document.querySelectorAll('.copia')) {
  const b = document.createElement('button');
  b.type = 'button'; b.textContent = 'Copiar'; caja.prepend(b);
  b.onclick = async () => {
    const pre = caja.querySelector('pre');
    try { await navigator.clipboard.writeText(pre.textContent); avisarEn(b, 'Copiado'); }
    catch { getSelection().selectAllChildren(pre); avisarEn(b, 'Pulsa Ctrl+C'); }
  };
}
