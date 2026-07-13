

**Boardly** es un gestor de tareas avanzado e inteligente basado en tableros visuales (estilo Trello) que integra flujos de automatización con **n8n** y un **asistente virtual con IA** en su página principal. Permite organizar actividades en estructuras de *Tableros*, *Tasklists* (Listas de tareas) y *Tasks* (Tareas), con la capacidad única de interactuar con tus datos mediante comandos de voz o texto y recibir notificaciones personalizadas directamente en tu **Telegram**.

---

## 🚀 Características Principales

*   **Organización Visual estilo Kanban:** Estructura limpia y dinámica mediante Tableros, Listas de Tareas y Tareas para un seguimiento intuitivo de tus proyectos.
*   **Asistente Virtual Integrado (AI Chat):** En la página principal cuentas con un chat interactivo. Puedes pedirle cosas en lenguaje natural como:
    > *"Dame todas las tareas del tablero calculo"*
*   **Seguridad y Aislamiento por Token:** Cada consulta que el asistente realiza al backend viaja de manera segura autenticada mediante un token de usuario. Esto garantiza que la IA solo busque y devuelva la información de los tableros del usuario en sesión, evitando fugas de información.
*   **Automatización Avanzada con n8n:** Las peticiones del chat se procesan mediante un webhook conectado a un flujo (workflow) en **n8n**. Este se encarga de estructurar la consulta, consumir la API REST del proyecto (extrayendo el JSON con las estructuras jerárquicas de listas y tareas) y retornar la respuesta formateada al chat en tiempo real.
*   **Notificaciones e Integración con Telegram:** El sistema te permite expandir la experiencia llevando la respuesta de tus consultas o resúmenes de tus tableros directamente a tu chat de Telegram de forma automatizada.

---

## 🛠️ Stack Tecnológico

*   **Backend:** Python / Django (Django REST Framework para la API)
*   **Base de Datos:** SqlLite
*   **Automatización & Orquestación:** n8n (Webhooks, HTTP Request, Telegram Bot Node)
*   **Autenticación:** Token-based Authentication

---

## 🔄 Flujo de Funcionamiento del Asistente
<img width="1042" height="497" alt="Captura de pantalla 2026-07-12 183925" src="https://github.com/user-attachments/assets/374f5461-6d0c-4f1c-ba58-8d73428f1dff" />
