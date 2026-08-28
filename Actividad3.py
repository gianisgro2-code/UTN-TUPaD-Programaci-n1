# “Agenda de Turnos con nombres (Sin listas)“.

# Inicialización de variables simples para los turnos (vacíos)
lunes1 = lunes2 = lunes3 = lunes4 = ""
martes1 = martes2 = martes3 = ""

# 1. Pedir nombre del operador (solo letras)
operador = ""
while not operador.isalpha():
    operador = input("Ingrese el nombre del operador: ").strip()
    if not operador.isalpha():
        print("Error: El nombre debe contener solo letras.")

# 2. Menú principal
opcion = ""
while opcion != "5":
    print(f"\n--- MENÚ PRINCIPAL (Operador: {operador}) ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    
    opcion = input("Seleccione una opción: ").strip()

    # ---------------------------------------------------------
    # 3. RESERVAR TURNO
    # ---------------------------------------------------------
    if opcion == "1":
        dia = ""
        while dia != "1" and dia != "2":
            dia = input("Seleccione día (1=Lunes, 2=Martes): ").strip()
            if dia != "1" and dia != "2":
                print("Día inválido. Ingrese 1 o 2.")

        paciente = ""
        while not paciente.isalpha():
            paciente = input("Ingrese el nombre del paciente: ").strip()
            if not paciente.isalpha():
                print("Error: El nombre debe contener solo letras.")

        # Reserva Lunes
        if dia == "1":
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print(f"Error: El paciente '{paciente}' ya tiene un turno reservado el Lunes.")
            elif lunes1 == "":
                lunes1 = paciente
                print(f"Turno reservado exitosamente en Lunes - Turno 1 para {paciente}.")
            elif lunes2 == "":
                lunes2 = paciente
                print(f"Turno reservado exitosamente en Lunes - Turno 2 para {paciente}.")
            elif lunes3 == "":
                lunes3 = paciente
                print(f"Turno reservado exitosamente en Lunes - Turno 3 para {paciente}.")
            elif lunes4 == "":
                lunes4 = paciente
                print(f"Turno reservado exitosamente en Lunes - Turno 4 para {paciente}.")
            else:
                print("No hay cupos disponibles para el día Lunes.")

        # Reserva Martes
        elif dia == "2":
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print(f"Error: El paciente '{paciente}' ya tiene un turno reservado el Martes.")
            elif martes1 == "":
                martes1 = paciente
                print(f"Turno reservado exitosamente en Martes - Turno 1 para {paciente}.")
            elif martes2 == "":
                martes2 = paciente
                print(f"Turno reservado exitosamente en Martes - Turno 2 para {paciente}.")
            elif martes3 == "":
                martes3 = paciente
                print(f"Turno reservado exitosamente en Martes - Turno 3 para {paciente}.")
            else:
                print("No hay cupos disponibles para el día Martes.")

    # ---------------------------------------------------------
    # 4. CANCELAR TURNO
    # ---------------------------------------------------------
    elif opcion == "2":
        dia = ""
        while dia != "1" and dia != "2":
            dia = input("Seleccione día (1=Lunes, 2=Martes): ").strip()
            if dia != "1" and dia != "2":
                print("Día inválido. Ingrese 1 o 2.")

        paciente = ""
        while not paciente.isalpha():
            paciente = input("Ingrese el nombre del paciente a cancelar: ").strip()
            if not paciente.isalpha():
                print("Error: El nombre debe contener solo letras.")

        cancelado = False
        if dia == "1":
            if lunes1 == paciente:
                lunes1 = ""
                cancelado = True
            elif lunes2 == paciente:
                lunes2 = ""
                cancelado = True
            elif lunes3 == paciente:
                lunes3 = ""
                cancelado = True
            elif lunes4 == paciente:
                lunes4 = ""
                cancelado = True
        elif dia == "2":
            if martes1 == paciente:
                martes1 = ""
                cancelado = True
            elif martes2 == paciente:
                martes2 = ""
                cancelado = True
            elif martes3 == paciente:
                martes3 = ""
                cancelado = True

        if cancelado:
            print(f"El turno de '{paciente}' fue cancelado con éxito.")
        else:
            print(f"No se encontró ningún turno a nombre de '{paciente}' en ese día.")

    # ---------------------------------------------------------
    # 5. VER AGENDA DEL DÍA
    # ---------------------------------------------------------
    elif opcion == "3":
        dia = ""
        while dia != "1" and dia != "2":
            dia = input("Seleccione día (1=Lunes, 2=Martes): ").strip()
            if dia != "1" and dia != "2":
                print("Día inválido. Ingrese 1 o 2.")

        if dia == "1":
            print("\n--- AGENDA LUNES ---")
            print(f"Turno 1: {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"Turno 2: {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"Turno 3: {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"Turno 4: {lunes4 if lunes4 != '' else '(libre)'}")
        elif dia == "2":
            print("\n--- AGENDA MARTES ---")
            print(f"Turno 1: {martes1 if martes1 != '' else '(libre)'}")
            print(f"Turno 2: {martes2 if martes2 != '' else '(libre)'}")
            print(f"Turno 3: {martes3 if martes3 != '' else '(libre)'}")

    # ---------------------------------------------------------
    # 6. RESUMEN GENERAL
    # ---------------------------------------------------------
    elif opcion == "4":
        # Conteo Lunes
        ocupados_lunes = 0
        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1
        libres_lunes = 4 - ocupados_lunes

        # Conteo Martes
        ocupados_martes = 0
        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1
        libres_martes = 3 - ocupados_martes

        print("\n--- RESUMEN GENERAL ---")
        print(f"Lunes  -> Ocupados: {ocupados_lunes} | Disponibles: {libres_lunes}")
        print(f"Martes -> Ocupados: {ocupados_martes} | Disponibles: {libres_martes}")

        # Día con más turnos
        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos ocupados: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos ocupados: Martes")
        else:
            print("Día con más turnos ocupados: Empate entre Lunes y Martes")

    # ---------------------------------------------------------
    # CERRAR SISTEMA O ERROR
    # ---------------------------------------------------------
    elif opcion == "5":
        print(f"\nSistema cerrado por el operador {operador}. ¡Hasta luego!")
    else:
        print("Opción no válida. Por favor, intente de nuevo.")