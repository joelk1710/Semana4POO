class Producto:
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def __str__(self):
        return self.nombre + " - " + self.categoria + " - Precio: " + str(self.precio)