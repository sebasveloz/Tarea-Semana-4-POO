# Clase que representa un producto del restaurante

class Producto:
    def __init__(self, codigo, nombre, precio, categoria):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    # Método para mostrar información del producto
    def mostrar_informacion(self):
        return f"{self.codigo} - {self.nombre} - ${self.precio} - {self.categoria}"

    # Representación del objeto como texto
    def __str__(self):
        return self.mostrar_informacion()