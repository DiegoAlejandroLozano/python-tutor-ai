# chatbot.py

from personalidad import PERSONALIDAD
from dotenv       import load_dotenv

from langchain.chat_models         import init_chat_model
from langchain_core.prompts        import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages       import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser

import os

class ChatBot:
    """
    Clase principal que gestiona la lógica de un tutor de Python basado en IA.
    
    Esta clase inicializa un modelo de lenguaje de OpenAI, gestiona la memoria
    de la conversación y configura el comportamiento del bot mediante un prompt
    de personalidad específico.
    """

    CONFIGURACION_MODELO = {
        "model"        : "gpt-4o-mini",
        "temperature"  : 0.1,
        "max_tokens"   : 400,
        "timeout"      : 30,
        "max_retries"  : 2,
        "model_kwargs" : {}
    }
    
    def __init__(self):
        """
        Inicializa el chatbot cargando variables de entorno, configurando
        el prompt y estableciendo la cadena de ejecución (chain) de LangChain.
        
        Raises:
            RuntimeError: Si no se encuentra la clave API de OpenAI.
        """
        load_dotenv(dotenv_path=".env")

        # Se define la memoria del modelo
        self.memoria = []

        # Se verifica que se encuentre la API_KEY
        if not os.getenv("OPENAI_API_KEY"):
            raise RuntimeError(
                "Falta OPENAI_API_KEY. Configúrala como variable de entorno o en .venv"
            )
        
        # Se define el guión
        prompt_template = ChatPromptTemplate.from_messages([
            ("system", PERSONALIDAD),
            MessagesPlaceholder(variable_name="historia"),
            ("user", '{input}')
        ])

        # Se crea el modelo
        llm = init_chat_model(
            model_provider="openai",
            **self.CONFIGURACION_MODELO
        )

        # Se define la cadena
        self.chain = prompt_template | llm | StrOutputParser()

    def _actualizar_memoria(self, input:str, answer:str):
        """
        Agrega la interacción actual a la historia de mensajes.
        
        Mantiene una ventana deslizante de los últimos 10 mensajes para 
        evitar el exceso de tokens en el contexto.

        Args:
            input (str): El mensaje enviado por el usuario.
            answer (str): La respuesta generada por el modelo de IA.
        """
        self.memoria.append(HumanMessage(content=input))
        self.memoria.append(AIMessage(content=answer))
        self.memoria[:] = self.memoria[-10:]

    def generar_respuesta(self, input:str):
        """
        Procesa la entrada del usuario y genera una respuesta en tiempo real (streaming).
        
        Utiliza el método stream de la cadena para imprimir fragmentos de texto 
        a medida que se generan y finalmente guarda la interacción en la memoria.

        Args:
            input (str): Pregunta o comentario del usuario.
        """
        respuesta_completa = ""
        print("Respuesta del Modelo: ", end="", flush=True)
        for chunk in self.chain.stream({
            "input"    : input,
            "historia" : self.memoria
        }):
            print(chunk, end="", flush=True)
            respuesta_completa += chunk
        print()
        self._actualizar_memoria(
            input  = input,
            answer = respuesta_completa
        )
        