from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre_restaurante):
        self.nombre_restaurante = nombre_restaurante
        self.lista_productos = []
        self.lista_clientes = []

    def agregar_producto(self, producto):
        self.lista_productos.append(producto)

    def registrar_cliente(self, cliente):
        self.lista_clientes.append(cliente)

    def mostrar_menu_completo(self):
        print("Menu de " + self.nombre_restaurante)
        for producto in self.lista_productos:
            print(producto)

    def mostrar_clientes_activos(self):
        print("Clientes actuales")
        for cliente in self.lista_clientes:
            print(cliente)