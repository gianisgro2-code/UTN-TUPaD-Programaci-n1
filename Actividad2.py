#  “Acceso al Campus y Menú Seguro”

# Credenciales correctas
usuario_correcto = "alumno"
clave_correcta = "python123"

# Intentos de login
intentos = 0
acceso = False

while intentos < 3 and acceso == False:

    intentos += 1

    usuario = input(f"Intento {intentos}/3 - Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso = True
    else:
        print("Error: credenciales inválidas.")

# Si no pudo ingresar después de 3 intentos
if acceso == False:
    print("Cuenta bloqueada.")

else:
    # Menú
    opcion = ""

    while opcion != "4":

        print()
        print("1) Estado")
        print("2) Cambiar clave")
        print("3) Mensaje")
        print("4) Salir")

        opcion = input("Opción: ")

        # Validar que sea un número
        if not opcion.isdigit():
            print("Error: ingrese un número válido.")

        # Validar que esté entre 1 y 4
        elif int(opcion) < 1 or int(opcion) > 4:
            print("Error: opción fuera de rango.")

        elif opcion == "1":
            print("Inscripto")

        elif opcion == "2":
            nueva_clave = input("Nueva clave: ")

            if len(nueva_clave) < 6:
                print("Error: mínimo 6 caracteres.")

            else:
                confirmacion = input("Confirmar nueva clave: ")

                if nueva_clave == confirmacion:
                    clave_correcta = nueva_clave
                    print("Clave cambiada correctamente.")
                else:
                    print("Error: las claves no coinciden.")

        elif opcion == "3":
            print("¡Vos podés lograrlo, seguí adelante!")

        elif opcion == "4":
            print("Sesión finalizada.")