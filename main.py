# main.py

from chatbot import ChatBot

def main():
    """
    Punto de entrada principal para la ejecución del tutor interactivo PyMentor.
    
    Este método inicializa una instancia de la clase ChatBot y gestiona el bucle 
    principal de interacción (REPL) entre el usuario y el modelo, permitiendo 
    consultas continuas hasta que se decida finalizar el programa.
    """
    chatBot = ChatBot()
    while True:
        entrada   = input("Entrada: ")
        chatBot.generar_respuesta(input=entrada)

if __name__ == "__main__":
    main()