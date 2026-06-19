# Archivo principal del programa

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear el restaurante
mi_restaurante = Restaurante()

# Crear productos
producto1 = Producto(1, "Pizza Familiar", 12.50, "Comida")
producto2 = Producto(2, "Hamburguesa", 6.00, "Comida")
producto3 = Producto(3, "Jugo Natural", 2.50, "Bebida")

# Crear clientes
cliente1 = Cliente("0201234567", "Sebastian Veloz", "0960790707")
cliente2 = Cliente("0209876543", "María López", "0987654321")

# Agregar productos al restaurante
mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)
mi_restaurante.agregar_producto(producto3)

# Agregar clientes al restaurante
mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)

# Mostrar información almacenada
mi_restaurante.mostrar_productos()
mi_restaurante.mostrar_clientes()