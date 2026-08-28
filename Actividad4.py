# “Escape Room: La Bóveda”


# Variables iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

# Pedir nombre del agente
nombre = input("Ingrese el nombre del agente: ")

while nombre == "" or not nombre.isalpha():
    print("Error: ingrese un nombre que contenga solo letras.")
    nombre = input("Ingrese el nombre del agente: ")

# Variable para controlar la racha de forzar cerraduras
forzar_seguidas = 0

# Juego
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and alarma == False:

    print()
    print("================================")
    print("AGENTE:", nombre)
    print("Energía:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)
    print("Alarma:", alarma)
    print("Código parcial:", codigo_parcial)
    print("================================")

    print("1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Seleccione una opción: ")

    # Validar opción
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error: ingrese una opción válida (1-3).")
        opcion = input("Seleccione una opción: ")

    # Convertir opción a entero
    opcion = int(opcion)

    # OPCIÓN 1: FORZAR CERRADURA
    if opcion == 1:

        forzar_seguidas += 1

        # Costo normal
        energia -= 20
        tiempo -= 2

        # Regla anti-spam: tercera vez seguida
        if forzar_seguidas == 3:
            print("La cerradura se trabó.")
            print("¡Alarma activada!")
            alarma = True

        else:

            # Riesgo de alarma si la energía está por debajo de 40
            if energia < 40:

                numero = input("Riesgo de alarma. Elija un número del 1 al 3: ")

                while not numero.isdigit() or int(numero) < 1 or int(numero) > 3:
                    print("Error: ingrese un número entre 1 y 3.")
                    numero = input("Riesgo de alarma. Elija un número del 1 al 3: ")

                numero = int(numero)

                if numero == 3:
                    alarma = True
                    print("¡Alarma activada!")

            # Si no hay alarma, se abre la cerradura
            if alarma == False:
                cerraduras_abiertas += 1
                print("¡Cerradura abierta!")

    # OPCIÓN 2: HACKEAR PANEL
    elif opcion == 2:

        # Se corta la racha de forzar
        forzar_seguidas = 0

        energia -= 10
        tiempo -= 3

        print("Iniciando hackeo...")

        # For de 4 pasos
        for paso in range(1, 5):
            codigo_parcial += "A"
            print("Paso", paso, "- Progreso:", codigo_parcial)

        # Si el código tiene 8 o más caracteres
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("¡Código completo! Se abrió una cerradura.")

        else:
            print("El código todavía no es suficiente.")

    # OPCIÓN 3: DESCANSAR
    elif opcion == 3:

        # Se corta la racha de forzar
        forzar_seguidas = 0

        energia += 15

        # Máximo 100 de energía
        if energia > 100:
            energia = 100

        tiempo -= 1

        # Si hay alarma, pierde 10 de energía extra
        if alarma == True:
            energia -= 10

        print("Descansaste.")
        print("Energía actual:", energia)

    # Bloqueo por alarma
    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        print()
        print("================================")
        print("BLOQUEO DE SEGURIDAD")
        print("La alarma se activó y el sistema se bloqueó.")
        print("DERROTA")
        print("================================")
        break


# Condiciones finales
if cerraduras_abiertas == 3:
    print()
    print("================================")
    print("¡VICTORIA!")
    print("Abriste las 3 cerraduras.")
    print("================================")

elif alarma == True and tiempo <= 3:
    # Ya se mostró el mensaje de bloqueo
    pass

elif energia <= 0 or tiempo <= 0:
    print()
    print("================================")
    print("DERROTA")
    print("Te quedaste sin energía o sin tiempo.")
    print("================================")

