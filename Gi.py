import os

archivo = "productos.txt"

# Crear el archivo si no existe
if not os.path.exists(archivo):
    open(archivo, "w").close()

while True:
    print("\n--- REGISTRO DE PRODUCTOS ---")

    producto = input("Nombre del producto: ")
    categoria = input("Categoría: ")
    precio = float(input("Precio: "))
    existencia = int(input("Existencia: "))

    # Asignar ID automáticamente
    with open(archivo, "r") as f:
        lineas = f.readlines()

    id_producto = len(lineas) + 1

    # Guardar información
    with open(archivo, "a") as f:
        f.write(f"ID: {id_producto}\n")
        f.write(f"Producto: {producto}\n")
        f.write(f"Categoría: {categoria}\n")
        f.write(f"Precio: ${precio}\n")
        f.write(f"Existencia: {existencia}\n")
        f.write("----------------------\n")

    print("\n¡Producto registrado correctamente!")

    continuar = input("¿Deseas registrar otro producto? (si/no): ")

    if continuar.lower() != "si":
        break

print("\nPrograma finalizado.")
