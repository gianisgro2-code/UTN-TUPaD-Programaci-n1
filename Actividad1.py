# "Caja de kiosco"

# Pedir nombre del cliente
nombre = input("Ingrese el nombre del cliente: ")

while nombre == "" or not nombre.isalpha():
    print("Error: ingrese un nombre que contenga solo letras.")
    nombre = input("Ingrese el nombre del cliente: ")

# Pedir cantidad de productos
cantidad_productos = input("Ingrese la cantidad de productos: ")

while not cantidad_productos.isdigit() or int(cantidad_productos) <= 0:
    print("Error: ingrese un número entero positivo.")
    cantidad_productos = input("Ingrese la cantidad de productos: ")

cantidad_productos = int(cantidad_productos)

# Inicializar totales
total_sin_descuentos = 0
total_con_descuentos = 0

# Pedir datos de cada producto
for i in range(cantidad_productos):

    precio = input(f"Ingrese el precio del producto {i + 1}: ")

    while not precio.isdigit():
        print("Error: ingrese un precio entero.")
        precio = input(f"Ingrese el precio del producto {i + 1}: ")

    precio = int(precio)

    descuento = input("¿Tiene descuento? (S/N): ")

    while descuento.lower() != "s" and descuento.lower() != "n":
        print("Error: ingrese S o N.")
        descuento = input("¿Tiene descuento? (S/N): ")

    total_sin_descuentos += precio

    if descuento.lower() == "s":
        precio_con_descuento = precio * 0.90
    else:
        precio_con_descuento = precio

    total_con_descuentos += precio_con_descuento

# Cálculos finales
ahorro_total = total_sin_descuentos - total_con_descuentos
promedio = float(total_con_descuentos) / cantidad_productos

# Mostrar resultados
print()
print("Cliente:", nombre)
print("Total sin descuentos:", total_sin_descuentos)
print(f"Total con descuentos: {total_con_descuentos:.2f}")
print(f"Ahorro total: {ahorro_total:.2f}")
print(f"Promedio por producto: {promedio:.2f}")