# Tarea Semana 4 - Programación Orientada a Objetos

## Nombre del estudiante
Sebastian Veloz

## Descripción del sistema

Se desarrolló un sistema básico de gestión de restaurante utilizando Programación Orientada a Objetos en Python. El programa permite registrar productos y clientes y mostrar la información almacenada.

## Estructura del proyecto

```
restaurante_app/
│
├── modelos/
│   ├── producto.py
│   └── cliente.py
│
├── servicios/
│   └── restaurante.py
│
└── main.py
```

## Explicación

- producto.py contiene la clase Producto.
- cliente.py contiene la clase Cliente.
- restaurante.py contiene la clase Restaurante, encargada de administrar productos y clientes.
- main.py es el archivo principal desde donde se ejecuta el programa.

## Reflexión

La modularización permite organizar el código de manera más clara y facilita el mantenimiento del software. Separar las responsabilidades en diferentes archivos mejora la comprensión y hace más sencillo ampliar el sistema en el futuro.