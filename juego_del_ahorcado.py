import random


def obtener_palabra_secreta() -> str:
    palabras = [
        "python",
        "javascript",
        "java",
        "angular",
        "django",
        "tensorflow",
        "react",
        "typescript",
        "git",
        "flask",
    ]
    return random.choice(palabras)


def mostrar_progreso(palabra_secreta, letras_adivinadas):
    adivinado = ""

    for letra in palabra_secreta:
        if letra in letras_adivinadas:
            adivinado += letra
        else:
            adivinado += "_"

    return adivinado


def juego_ahorcado():
    palabra_secreta = obtener_palabra_secreta()
    letras_adivinadas = []
    intentos = 7
    juego_terminado = False

    print("Bienbenido al juego del ahorcado")
    print(f"Tienes {intentos} intentos para adivinar la palabra secreta")
    print(
        (mostrar_progreso(palabra_secreta, letras_adivinadas)),
        "Las letras que conforman la palabra secreta son:",
        len(palabra_secreta),
    )

    while not juego_terminado > 0:
        adivinanza = input("Introduce una letra: ").lower()
        if len(adivinanza) != 1 or not adivinanza.isalpha():
            print(
                ("Por favor solo introduce una letra del abecedario (de la A a la Z)")
            )
        elif adivinanza in letras_adivinadas:
            print("Letra ya adivinada, por favor intenta con otra")
        else:
            letras_adivinadas.append(adivinanza)

            if adivinanza in palabra_secreta:
                print(
                    f"!Bien hecho! '{adivinanza}' es parte de la palabra secreta. !Sigue asi!"
                )
            else:
                intentos -= 1
                print(
                    f"!No te rindas! la letra '{adivinanza}' no pertenece a la palabra secreta."
                )
                print(f"Te quedan '{intentos}' intentos.")

        progreso_actual = mostrar_progreso(palabra_secreta, letras_adivinadas)
        print(progreso_actual)

        if "_" not in progreso_actual:
            juego_terminado = True
            print(
                f"!Felicitaciones has ganado el juego del ahorcado! La palabra secreta es {palabra_secreta.upper()}"
            )

        if intentos == 0:
            print(
                f"Juego terminado. Te has quedado si intentos. La palabra secreta era {palabra_secreta.upper()}"
            )
        break


juego_ahorcado()
