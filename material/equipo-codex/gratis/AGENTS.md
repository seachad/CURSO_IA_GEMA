# Cómo trabaja este equipo

Cuando se pida un cambio en el juego, usa los subagentes en este orden y espera a que acabe cada uno:

1. `planner` escribe el plan. Guárdalo en `plan.md`.
2. `planner_critic` lo revisa. Guarda su respuesta en `critica.md`.
3. Si dice CORREGIR, `planner` rehace el plan una sola vez.
4. Enseña el plan a la persona y espera su visto bueno.
5. `programmer` cambia `juego.html`.
6. `tester` lo comprueba. Guarda su respuesta en `pruebas.md`.
7. Si dice ARREGLAR, `programmer` corrige y `tester` repite. Como mucho dos vueltas; después, para y cuenta qué falta.

No lances dos subagentes a la vez: cada uno necesita el trabajo del anterior.
