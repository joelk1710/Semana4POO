from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

if __name__ == "__main__":
    mi_restaurante = Restaurante("Gourmet Universitario")

    plato1 = Producto("Hamburguesa con Queso", 6.50, "Plato Fuerte")
    plato2 = Producto("Papas Supremas", 3.50, "Entrada")
    bebida1 = Producto("Iced Coffee", 2.25, "Bebida")

    cliente1 = Cliente("Joel Cabrera", "1105432109", 5)
    cliente2 = Cliente("Ana Martinez", "1709876543", 3)

    mi_restaurante.agregar_producto(plato1)
    mi_restaurante.agregar_producto(plato2)
    mi_restaurante.agregar_producto(bebida1)

    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    mi_restaurante.mostrar_menu_completo()
    print()
    mi_restaurante.mostrar_clientes_activos()