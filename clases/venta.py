from datetime import datetime


class Venta:
    def __init__(self, cliente, lista_de_productos):
        self.cliente = cliente
        self.lista_de_productos = lista_de_productos
        self.fecha = datetime.now() #se crea la fecha en el momento que se instancie
        self.total = self.calcular_total() #el total se va a calcular con un metodo propio de esta misma clase.

    def calcular_total(self):
        return sum(producto.precio for producto in self.lista_de_productos)
    
    def regitrar_venta(self):
        self.cliente.registrar_compra(self)
        return f"Venta registrada: {self.mostrar_informacion()}"
    
    def mostrar_informacion(self):
        productos = ", ".join([producto.nombre for producto in self.lista_de_productos])
        #vamos a unir los procutos utilizando una , y espacio y 
        # los nombres los sacamos de la lista de predocutos y tomar el nombre
        return f"Cliente: {self.cliente.nombre}, Productos: {productos}, Total: {self.total}"
    
    
