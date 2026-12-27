# Relevo: Vértice

## Objetivo
Un juego de navegador en primera persona: una nave vuela por un túnel de líneas, esquiva muros y dispara a drones.

## Estado actual
- Funciona: movimiento, disparos, puntos, 3 vidas, récord y dificultad que sube con los puntos.
- La última versión buena es juego.html.

## Decisiones
- Un solo archivo HTML, sin nada externo, para poder abrirlo con doble clic.
- El 3D se hace dividiendo x e y entre la distancia z, sin librerías.
- Tras un golpe, la nave no pierde más vidas durante un momento, porque antes perdía varias seguidas.

## Lo que no funcionó
- Subir la velocidad con el tiempo: se volvía imposible aunque jugaras bien.

## Pendiente
- No hay sonido.
- El récord se borra al cerrar la página.

## Siguiente paso
Añadir un sonido al disparar y un botón para silenciarlo.

## Normas
- Un solo cambio cada vez.
- Devolver siempre el archivo completo.
