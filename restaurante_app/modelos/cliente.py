# Clase que representa a un cliente

class Cliente:
    def __init__(self, cedula, nombre, telefono):
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono

    # Método para mostrar información del cliente
    def mostrar_informacion(self):
        return f"{self.cedula} - {self.nombre} - {self.telefono}"

    # Representación del objeto como texto
    def __str__(self):
        return self.mostrar_informacion()