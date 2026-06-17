cantidad = int(input("Cuantos productos desea registrar?"))

nombres = []
precios = []

for i in range(cantidad):
    nombre = input("Ingrese el nombre del producto: ")
    nombres.append(nombre)

    precio = float(input("Precio: "))

    while precio <= 0:
        print("El precio debe ser mayor que 0")
        precio = float(input("Ingrese nuevamente el precio: "))

    precios.append(precio)

print("\nProductos registrados:")

for i in range(len(nombres)):
    print("Producto:", nombres[i])
    print("Precio:", precios[i])

total = 0

for precio in precios:
    total = total + precio

promedio = total / cantidad

print("\nTotal de la compra:", total)
print("Precio promedio:", promedio)