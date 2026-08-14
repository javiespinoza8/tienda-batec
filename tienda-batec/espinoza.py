from productos_especificos import ProductoFisico, ProductoDigital

productos = [
    ProductoFisico("Mouse inalámbrico", 45.0, 3, peso_kg=0.3),
    ProductoFisico("Teclado mecánico", 120.0, 2, peso_kg=0.9),
    ProductoDigital("Licencia antivirus", 60.0, 1),
]

for p in productos:
    print(p)
    print("  Subtotal:", p.calcular_subtotal())
    print("  Envío:", p.calcular_envio())