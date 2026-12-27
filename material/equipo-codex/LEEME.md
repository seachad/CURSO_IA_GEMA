# Equipo de subagentes para Codex

- `gratis/`: los cuatro papeles usan GPT-6 Luna, que es lo que ofrece la cuenta gratuita, con distinta profundidad de razonamiento.
- `de-pago/`: cada papel usa un modelo distinto. Necesita un plan que incluya GPT-6.3 Astra y GPT-6.2 Sol.

## Cómo se usa

1. Instala la aplicación de ChatGPT para ordenador e inicia sesión.
2. Abre en Codex la carpeta `gratis` o `de-pago`. Dentro hay una carpeta oculta, `.codex/agents`, con un archivo por papel.
3. Escribe: «Sigue AGENTS.md y usa los subagentes planner, planner_critic, programmer y tester para añadir un jefe final que aparezca a los 100 puntos».
4. Lee el plan antes de decir que sí.
5. Al terminar, mira qué ha cambiado en `proyecto.md`, la memoria que comparten todas las IAs.

Los subagentes gastan más tokens que un solo agente. Pruébalo con tu cuenta antes de clase: el acceso a Codex en la cuenta gratuita es limitado y puede no estar disponible todavía.

Documentación: https://learn.chatgpt.com/docs/agent-configuration/subagents (consultada el 27 de diciembre de 2026).
