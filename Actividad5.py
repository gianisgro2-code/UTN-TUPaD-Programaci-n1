# Escape Room:"La Arena del Gladiador"

print("--- BIENVENIDO A LA ARENA ---")

nombre_jugador = ""
while not nombre_jugador.isalpha():
    nombre_jugador = input("Nombre del Gladiador: ").strip()
    if not nombre_jugador.isalpha():
        print("Error: Solo se permiten letras.")

hp_jugador = 100
hp_enemigo = 100
pociones = 3

dano_pesado_base = 15
dano_enemigo = 12

juego_activo = True
turno_jugador = True

print("\n=== INICIO DEL COMBATE ===")

while hp_jugador > 0 and hp_enemigo > 0:
    print(f"\n{nombre_jugador} (HP: {hp_jugador}) vs Enemigo (HP: {hp_enemigo}) | Pociones: {pociones}")
    
    # --- TURNO DEL JUGADOR ---
    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")
    
    # Validación estricta del menú sin try/except
    opcion_valida = False
    opcion = ""
    while not opcion_valida:
        opcion = input("Opción: ").strip()
        if not opcion.isdigit():
            print("Error: Ingrese un número válido.")
        elif opcion != "1" and opcion != "2" and opcion != "3":
            print("Error: Debe ingresar 1, 2 o 3.")
        else:
            opcion_valida = True

    # Ejecución de la acción seleccionada
    if opcion == "1":
        # Acción A: Ataque Pesado
        dano_calculado = float(dano_pesado_base)
        if hp_enemigo < 20:
            dano_calculado = float(dano_pesado_base * 1.5)
            print("¡GOLPE CRÍTICO!")
        
        hp_enemigo -= int(dano_calculado)
        print(f"¡Atacaste al enemigo por {dano_calculado} puntos de daño!")

    elif opcion == "2":
        # Acción B: Ráfaga Veloz (Uso obligatorio de for)
        print(">> ¡Inicias una ráfaga de golpes!")
        for golpe in range(3):
            hp_enemigo -= 5
            print(" > Golpe conectado por 5 de daño")

    elif opcion == "3":
        # Acción C: Curar
        if pociones > 0:
            hp_jugador += 30
            pociones -= 1
            print(f"¡Te has curado 30 HP! Vida actual: {hp_jugador}")
        else:
            print("¡No quedan pociones! Pierdes la oportunidad de curarte.")

    # --- TURNO DEL ENEMIGO ---
    # El enemigo ataca solo si sigue con vida tras la acción del jugador
    if hp_enemigo > 0:
        hp_jugador -= dano_enemigo
        print(f">> ¡El enemigo te atacó por {dano_enemigo} puntos de daño!")

print("\n=== FIN DE LA BATALLA ===")
if hp_jugador > 0:
    print(f"¡VICTORIA! {nombre_jugador} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")