# Proyecto: Vértice

Versión: 3

## Objetivo
Un juego de navegador en primera persona: una nave vuela por un túnel de líneas, esquiva muros y dispara a drones. También tendrá una página web para presentarlo.

## Estado
- El juego funciona: movimiento, disparos, puntos, 3 vidas y dificultad que sube.
- Última versión buena: juego.html

## Decisiones
1. Un solo archivo HTML, sin nada externo. Por qué: se abre con doble clic.
2. El 3D se hace dividiendo entre la distancia. Por qué: no hace falta ninguna librería.
3. La velocidad sube con los puntos, no con el tiempo. Por qué: con el tiempo se volvía imposible.

## Lo que no funcionó
- Perder una vida en cada fotograma del choque. Ahora hay un momento de protección.

## Tareas
| Tarea | Quién | Estado |
| --- | --- | --- |
| Añadir un jefe final | IA que programa | Pendiente |
| Página web del juego | IA de la web | Pendiente |
| Buscar fallos en los choques | IA que revisa | Pendiente |

## Normas
- Leer este archivo antes de empezar y decir qué versión se ha leído.
- Solo la IA que programa cambia juego.html.
- Al terminar, proponer cambios. El archivo lo actualiza una persona.
