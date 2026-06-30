import pyttsx3

def vocaloid(texto):
    engine = pyttsx3.init()

    # Velocidad
    engine.setProperty('rate', 125)

    # Volumen
    engine.setProperty('volume', 1.0)

    # Obtener voces disponibles
    voices = engine.getProperty('voices')

    # Usar la primera voz disponible
    if len(voices) > 0:
        engine.setProperty('voice', voices[0].id)

    # Hablar
    engine.say(texto)
    engine.runAndWait()
