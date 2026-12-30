# Clase Seis - 30 de Diciembre del 2026

# Repaso

* Entrenar modelos
  * Machine Learning
    * Notebooks En python (o R)
    * Diseñar un pipeline visualmente con no-code
    * Reservar la capacidad de computo necesaria para el trabajo de entrenamiento
  * Custom Vision
    * Desarrollo de Casos de usl de Alto impacto

# Links

* Redes del profe
  * Cualquier duda lo pueden contactar al profe en...
    * https://www.instagram.com/mct.esteban.calabria/
    * https://www.linkedin.com/in/esteban-calabria-7a44401a/
  * MTM
    * https://www.metricsthatmatter.com/url/u.aspx?211A24FF6245456874

# Agentes

* Diferencia con un LLM
  * Prompt -> Respuesta
  * No tienen capacidad de interaccion con el mundo exterior
  * De uso general
* Agente
  * LLM + Orquestador + Tool (Herramientas) + BD (RAG) + System Prompt (Instrucciones Personalizadas)
    * Tambien se le puede agregar a los agentes Sklls
      * Capturan prompts y procedimientos que han resultado probados y efectivos en una tarea especifica con IA
      * https://www.skills.sh/
    * Tambien se pueden integrar herramientas tipo plugin con MCP
      * Model Context Protocol
      * https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro
      * https://registry.modelcontextprotocol.io/
    * RAG
      * https://www.instagram.com/p/C-qz5rBxByW/?img_index=1
      * Bases de Datos vectoriales
        * ChromaDB
        * FoundryIQ en Azure (Busqueda Semantica)
  * Uso especifico especializados en una tarea en particular

# Agentes en el mundo Microsoft

* Agentes Pre-Construidos
  * Agente Analista
    * Interprete de codigo
  * Agente Investigador
    * Busqueda Web Avanzada
  * Prompt-Coach
* Agentes de 365
  * Mas limitada las heramientas disponibles
    * No integra con MCP
  * Estan pensados para Informacion (integracion con 365) y system prompt
  * Para uso interno de la organizacion exclusivamente
* Agentes de Copilot Studio
  * https://copilotstudio.microsoft.com/
  * Parte de Power Platform
  * Copartir agentes fuera de la Organizacion
  * Resaltar importancia del Testing/Prueva
* Agentes de Azure
  * Generalmente pensados para usarse desde codigo
  * Tienen mas flexibilidad que todos los anteriores
  * Mas conocimiento y esfuerzo para desarrollarlo

## Agentes de Azure

* Iniciar el laboratori en Xtreme Labs

* Seguir las instrucciones de
  * https://github.com/MicrosoftLearning/mslearn-ai-fundamentals/blob/main/Instructions/Exercises/07-foundry-iq.md

* Crear un proyecto en Ai Foundry

* Crear un agente

* Instrucciones

```
You are an AI agent that advises employees on expenses policies and expense claim processes.
```

* Preguntas

```
What can you help me with?
```

```
How much can I claim for a taxi?
```

> [!NOTE]
> En la segunda pregunta el agente me responde basado en su conocimiento, da una respuesta aparentemente correcta pero mas cerca de una alucinacion porque no tiene grounding

* Vamos a usar como Grounding esta fuente de informacion:
  * https://microsoftlearning.github.io/mslearn-ai-fundamentals/data/expenses_policy.docx
 
* 
