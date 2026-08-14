from producto import Producto

p1 = Producto("Mouse inalámbrico", 45.0, 3)
p2 = Producto("Teclado mecánico", 120.0, 2)

for p in [p1, p2]:
    print(p)
    print("Subtotal:", p.calcular_subtotal())