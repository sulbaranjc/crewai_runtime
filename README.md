# Crewai Runtime

## Descripción general
Este proyecto implementa un agente autónomo para la gestión segura de un entorno de trabajo, usando herramientas controladas y tareas específicas. Está diseñado de forma modular y educativa, ideal para alumnos que desean entender cómo estructurar y proteger proyectos de agentes.

## Estructura del proyecto

```
crewai_runtime/
│   main.py
│   .gitignore
├── agents/
│   ├── __init__.py
│   └── admin_agent.py
├── config/
│   ├── __init__.py
│   └── settings.py
├── tasks/
│   ├── __init__.py
│   └── admin_tasks.py
├── tools/
│   ├── __init__.py
│   └── file_tools.py
└── workspace/
    └── main.py
    └── prueba/
        └── hola.txt
```

### 1. Modularidad
- **Agentes:** Definidos en `agents/`, cada uno con rol, objetivo y herramientas limitadas.
- **Herramientas:** En `tools/`, funciones para crear carpetas, archivos y ejecutar comandos, siempre restringidas al workspace.
- **Tareas:** En `tasks/`, cada tarea es clara y concreta, ideal para pruebas y extensiones.
- **Configuración:** En `config/`, variables sensibles y abstracciones para herramientas.

### 2. Seguridad
- El archivo `.gitignore` protege archivos sensibles, entornos virtuales, cachés y carpetas de pruebas.
- Las herramientas implementan controles para evitar acceso fuera del workspace.
- Los comandos permitidos son seguros y limitados.

### 3. Pedagogía
- El commit inicial documenta la estructura y objetivos.
- El README explica cada parte del proyecto, su función y cómo se relaciona.
- Ideal para aprender buenas prácticas en la gestión de agentes y proyectos Python.

## ¿Cómo usar el proyecto?
1. Clona el repositorio.
2. Instala dependencias y configura el entorno virtual.
3. Ejecuta `main.py` para iniciar el agente y probar tareas.
4. Extiende el proyecto añadiendo nuevas tareas o herramientas según tus necesidades.

## Recomendaciones
- Mantén el `.gitignore` actualizado para proteger archivos locales y sensibles.
- Usa la estructura modular para facilitar la extensión y el mantenimiento.
- Documenta cada cambio y commit de forma educativa.

---

**Este README está diseñado para que los alumnos comprendan la importancia de la seguridad, modularidad y documentación en proyectos de agentes autónomos.**