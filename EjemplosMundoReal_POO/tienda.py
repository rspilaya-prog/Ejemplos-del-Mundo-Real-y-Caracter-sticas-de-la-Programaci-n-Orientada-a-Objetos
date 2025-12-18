# Caso del mundo real: Sistema de una tienda
# Ejemplo de Programación Orientada a Objetos (POO)

class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def mostrar_info(self):
        print(f"Producto: {self.nombre} - Precio: ${self.precio}")


class Carrito:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)
        print(f"{producto.nombre} agregado al carrito.")

    def calcular_total(self):
        total = 0
        for producto in self.productos:
            total += producto.precio
        return total

    def mostrar_carrito(self):
        print("Productos en el carrito:")
        for producto in self.productos:
            producto.mostrar_info()
        print(f"Total a pagar: ${self.calcular_total()}")


# Programa principal
producto1 = Producto("Cuaderno", 2.50)
producto2 = Producto("Lápiz", 0.75)

carrito = Carrito()
carrito.agregar_producto(producto1)
carrito.agregar_producto(producto2)
carrito.mostrar_carrito()
