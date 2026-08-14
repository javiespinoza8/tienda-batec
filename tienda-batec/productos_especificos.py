from producto import Producto


class ProductoFisico(Producto):

    def __init__(self, nombre, precio, cantidad, peso_kg):
        super().__init__(nombre, precio, cantidad)
        self.peso_kg = peso_kg

    def calcular_envio(self):
        return self.peso_kg * 8  # Bs 8 por kg


class ProductoDigital(Producto):

    def calcular_envio(self):
        return 0  # Los productos digitales no tienen costo de envío