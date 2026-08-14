from abc import ABC, abstractmethod


class Producto(ABC):

    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.__precio = precio  # Atributo privado (Encapsulamiento)
        self.cantidad = cantidad

    @property
    def precio(self):
        """Getter: Permite leer el precio como un atributo normal."""
        return self.__precio

    @precio.setter
    def precio(self, nuevo_precio):
        """Setter: Valida que el precio nunca sea negativo al modificarlo."""
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo")
        self.__precio = nuevo_precio

    def calcular_subtotal(self):
        return self.precio * self.cantidad

    @abstractmethod
    def calcular_envio(self):
        """Método abstracto: Obliga a las clases hijas a definir su propio cálculo de envío."""
        pass

    def __str__(self):
        return f"{self.nombre} - {self.cantidad} unidades - Bs {self.precio}"