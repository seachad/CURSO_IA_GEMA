# Guion para quien da la clase

Son dos sesiones: la primera de 1 hora y la segunda de 45 minutos.

## Antes de la primera sesión (20 minutos)

- [ ] Abre la web del curso en un portátil como los de los alumnos.
- [ ] Haz el recorrido completo con una cuenta gratuita de ChatGPT, mejor si es la de un alumno: instrucciones, juego, relevo, skill y web.
- [ ] Mira si aparece **Skills** dentro de **Plugins**. Si no aparece, usa el plan B: pegar la receta como primer mensaje.
- [ ] Pide a los alumnos que lleguen con la sesión de ChatGPT iniciada y el portátil cargado.
- [ ] Las condiciones de OpenAI para Europa piden permiso de los padres a los menores de 18 años. Confírmalo con las familias.
- [ ] Prueba la wifi y ten el juego de ejemplo descargado por si falla.

## Sesión 1: tu primer juego (1 hora)

| Minuto | Qué se hace | Diapositivas | Si vas tarde |
| --- | --- | --- | --- |
| 0 a 4 | Juegas una partida y explicas el plan | 1 y 2 | Quita la partida |
| 4 a 15 | Modelo, tokens, contexto, API, costes, instrucciones y skills | 3 a 6 | Deja la API en un minuto |
| 15 a 19 | Práctica 1: normas fijas | 7 | Que lo hagan en casa |
| 19 a 37 | Práctica 2: el juego | 8 y 9 | No recortes esta parte |
| 37 a 45 | Práctica 3: relevo a un chat nuevo y revisión con otra IA | 10 y 11 | Haz solo el relevo y enseña la revisión en el proyector |
| 45 a 49 | Práctica 4: la skill | 12 | Enséñala tú en el proyector |
| 49 a 57 | Práctica 5: la web | 13 | Que lo hagan en casa |
| 57 a 60 | Cada uno enseña su juego | 14 | Que lo enseñen por parejas |

## Sesión 2: tu equipo de IAs (45 minutos)

Se da con [equipo.html](equipo.html) y las diapositivas 15 a 22.

| Minuto | Qué se hace | Diapositivas | Si vas tarde |
| --- | --- | --- | --- |
| 0 a 4 | Por qué repartir el trabajo entre subagentes | 15 y 16 | Un minuto |
| 4 a 10 | Varias IAs en el mismo proyecto: la memoria compartida, proyecto.md | 17 y 18 | Enseña el ejemplo y salta el caso de dos IAs a la vez |
| 10 a 14 | Qué modelo conviene a cada papel | 19 | No lo quites |
| 14 a 36 | Práctica: planner, planner_critic, programmer, tester y actualizar la memoria | 20 | Quita la vuelta de arreglos |
| 36 a 42 | Subagentes de verdad en Codex, en el proyector | 21 | Enseña solo un archivo de papel |
| 42 a 45 | ¿Ha merecido la pena? | 22 | Una pregunta por grupo |

**Qué es real y qué es simulado**

- La práctica con ChatGPT gratuito es una simulación: cuatro chats y los alumnos llevan los archivos de uno a otro. Todos usan GPT-6 Luna; lo que cambia es activar o no Think.
- La demostración con Codex usa subagentes reales. La cuenta gratuita tiene acceso limitado y solo a GPT-6 Luna. Para un modelo distinto por papel hace falta un plan de pago.

**Antes de la segunda sesión**

- [ ] Descarga [equipo-codex.zip](material/equipo-codex.zip) y prueba la carpeta que corresponda a tu cuenta. No está probado en Codex: comprueba que lanza los cuatro subagentes.
- [ ] Ten a mano una grabación o capturas por si Codex tarda más de 6 minutos.
- [ ] Haz grupos de cuatro, o de dos con dos papeles cada uno.

## Problemas habituales

- **El 3D no sale:** al segundo intento fallido, que pidan la versión plana, vista desde arriba. Las mejoras y el resto de la clase son iguales.
- **ChatGPT va lento o se acaban los mensajes:** que trabajen por parejas, o que carguen el juego de ejemplo en el Probador y cambien los números del principio.
- **El juego sale en blanco:** suele faltar parte del código. Que pidan otra vez el archivo completo.
- **El chat nuevo no entiende el proyecto:** suele faltar el código. El botón «Copiar todo para el chat nuevo» junta el relevo y lo que haya en el Probador.
- **El relevo dice cosas que no son:** es normal en un chat ya liado. Que lo corrijan a mano antes de pasarlo.
- **Dos IAs dan versiones distintas de proyecto.md:** ninguna de las dos manda. Que junten los cambios con el botón de la web, decidan las contradicciones y suban el número de versión.
- **El botón «Jugar» no abre nada:** `index.html` y `juego.html` tienen que estar en la misma carpeta y llamarse exactamente así.

## Comprobado el 27 de diciembre de 2026

- [Precios de la API de OpenAI](https://developers.openai.com/api/docs/pricing)
- [Planes de ChatGPT](https://chatgpt.com/pricing/): la cuenta gratuita incluye Skills y 27.000 tokens de contexto en el modo Instant
- [Codex por planes](https://learn.chatgpt.com/docs/pricing) y [subagentes](https://learn.chatgpt.com/docs/agent-configuration/subagents)
- [Condiciones de uso para Europa](https://openai.com/policies/eu-terms-of-use/)

Los menús y los límites cambian a menudo. Los prompts no se han probado con una cuenta de alumno: hazlo antes de la clase.
