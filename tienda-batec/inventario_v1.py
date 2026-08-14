def agregar_producto(inventario, nombre, precio, cantidad):
    producto = {"nombre": nombre, "precio": precio, "cantidad": cantidad}
    inventario.append(producto)


def calcular_total(inventario):
    total = 0
    for p in inventario:
        total += p["precio"] * p["cantidad"]
    return total


def aplicar_descuento(precio, porcentaje):
    return precio - (precio * porcentaje / 100)


# --- Programa principal ---
inventario = []

agregar_producto(inventario, "Mouse inalámbrico", 45.0, 3)
agregar_producto(inventario, "Teclado mecánico", 120.0, 2)

for p in inventario:
    print(f"{p['nombre']} - {p['cantidad']} unidades - Bs {p['precio']}")

print("Total del inventario:", calcular_total(inventario))
print("Precio con 10% de descuento:", aplicar_descuento(120.0, 10))