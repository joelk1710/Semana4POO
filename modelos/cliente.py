class Cliente:
    def __init__(self, nombre, cedula, mesa_asignada):
        self.nombre = nombre
        self.cedula = cedula
        self.mesa_asignada = mesa_asignada

    def __str__(self):
        return "Cliente: " + self.nombre + " (Cedula: " + self.cedula + ") - Mesa: " + str(self.mesa_asignada)