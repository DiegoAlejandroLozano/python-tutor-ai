# Tutor de Programación Especializado en Python

Asistente conversacional diseñado para guiar a estudiantes en el aprendizaje de Python. Utiliza Inteligencia Artificial para ofrecer respuestas concisas y reorientar cualquier consulta técnica hacia el ecosistema de Python.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat&logo=langchain&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat&logo=openai&logoColor=white)
![Model](https://img.shields.io/badge/Model-GPT--4o--mini-orange?style=flat)

---

## 📖 Descripción

Este proyecto implementa un chatbot con capacidades de **streaming** y **memoria contextual**. Actúa bajo una personalidad estricta: solo enseña Python. Si el usuario intenta preguntar por otros lenguajes como Java o C++, el tutor redirige la conversación hacia la solución equivalente en Python.

## 🛠️ Tecnologías Utilizadas

* **Python**: Lenguaje base del proyecto.
* **LangChain**: Framework para la orquestación del modelo de lenguaje y la gestión de prompts.
* **OpenAI GPT-4o-mini**: Motor de IA para la generación de respuestas.
* **Dotenv**: Gestión de variables de entorno para seguridad de API Keys.

## 🚀 Instalación y Configuración

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/DiegoAlejandroLozano/python-tutor-ai.git](https://github.com/DiegoAlejandroLozano/python-tutor-ai.git)
    cd python-tutor-ai
    ```

2.  **Configurar el entorno virtual:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # En Windows: .venv\Scripts\activate
    ```

3.  **Instalar dependencias:**
    Asegúrate de tener el archivo `requirements.txt` en la raíz y ejecuta:
   ```bash
   pip install -r requirements.txt
   ```

4.  **Variables de entorno:**
    Crea un archivo `.env` en la raíz del proyecto y añade tu clave:
    ```env
    OPENAI_API_KEY=tu_api_key_aqui
    ```

## 🖥️ Uso

Para iniciar el tutor, simplemente ejecuta el archivo principal:

```bash
python main.py
```

### Características de la Interacción:
* **Streaming**: Las respuestas se muestran en tiempo real palabra por palabra.
* **Memoria**: El bot recuerda los últimos 10 mensajes de la conversación para mantener el contexto.
* **Concisión**: Respuestas limitadas a un máximo de 50 palabras para facilitar el aprendizaje directo.

## 📁 Estructura del Proyecto
* `main.py`: Punto de entrada de la aplicación y bucle de interacción.
* `chatbot.py`: Lógica del agente, configuración del LLM y gestión de memoria.
* `personalidad.py`: Definición del sistema de reglas y comportamiento del tutor.