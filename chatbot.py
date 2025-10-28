import datetime

def talk( pregunta, nombre_bot= "ChatBot"):
    respuesta = ""
    return respuesta

def calcular_edad():
    ano = int(input("¿En qué año naciste? "))
    mes = int(input("¿En qué mes naciste? "))
    dia = int(input("¿En qué día naciste? "))

    edad = datetime.date.today().year - ano
    if datetime.date.today().month < int(mes) or (datetime.date.today().month == int(mes) and datetime.date.today().day < int(dia)):
        edad -= 1
        return "Entonces tienes {edad} años. "

def obtener_capital(pregunta):
    paises_y_capitales = {
        "francia": "París",
        "españa": "Madrid",
        "alemania": "Berlín",
        "italia": "Roma",
        "portugal": "Lisboa",
        "argentina": "Buenos Aires",
        "méxico": "Ciudad de México",
        "estados unidos": "Washington D.C.",
        "rusia": "Moscú",
    }

    for pais, capital in paises_y_capitales.items():
        if pais.lower() == "brasil":
            return f"{capital} de Brasil... si claro, y de Rusia, Rusilla."
        if pais in pregunta.lower():
            return f"La capital de {pais.capitalize()} es {capital}."
        else:
            return f"¿Eso es un país?."
    return "No conozco la capital de ese país."
def identificar_pregunta(pregunta):
    pregunta = pregunta.lower()

    if "hora" in pregunta:
        return "hora" 
    elif "fecha" in pregunta:
        return "fecha" 
    elif "tiempo" in pregunta:
        return "clima"
    elif "calcula" in pregunta or "calcular" in pregunta:
        return "calculo"
    elif "edad" in pregunta:
        return "edad"
    elif "adiós" in pregunta or "salir" in pregunta or "cerrar" in pregunta:
        return "cerrar"
    else:
        return "desconocida"

chat_activo = True
nombre_bot = "ChatBot"
print(f"{nombre_bot}: ¡Hola! ¿como quieres que me llame hoy?")
nombre_bot=input("Pon el nombre de tu bot: ")

while chat_activo:
    pregunta = input("Tú: ")
    tema_pregunta = identificar_pregunta(pregunta)
    if tema_pregunta == "edad":
        respuesta = calcular_edad()
    elif tema_pregunta == "hora":
        respuesta = f"La hora actual es {datetime.datetime.now().strftime('%H:%M:%S')}."
    elif tema_pregunta == "capital":
        respuesta = obtener_capital(pregunta)
    elif tema_pregunta == "cerrar":
        respuesta = "¡Adiós! ¡Que tengas un buen día!"
        chat_activo = False
    else:
        respuesta = "Lo siento, no entiendo la pregunta."
    print(f"{nombre_bot}: "+ respuesta)
    