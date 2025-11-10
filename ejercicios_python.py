"""
1. Variables y Tipos de Datos:
o Crea una variable llamada nombre_empresa y asígnale el valor
"TechSolutions".
o Crea una variable llamada año_fundacion y asígnale el valor 2010.
o Imprime el tipo de dato de ambas variables.
"""
print("----------------------------------------------------------------------------")

nombre_empresa = "TechSolutions"

print(type(nombre_empresa))

año_fundacion = 2010

print(type(año_fundacion))
print("----------------------------------------------------------------------------")

"""
2. Estructuras de Control:
o Escribe un programa que pida al usuario ingresar un número y determine si es
positivo, negativo o cero.
o Crea un bucle for que imprima los números del 1 al 10.
"""
for i in range(10):
     print(i+1)
     
print("----------------------------------------------------------------------------")
"""
3. Define una función llamada calcular_iva que tome como parámetro el precio
de un producto y devuelva el precio con el IVA (21%) incluido.
Llama a la función con un precio de 100 y muestra el resultado.
"""
def calcular_iva(sueldo):
    # Bloque de código de la función (con sangría)
    resultado = (sueldo) + (sueldo*0.21)
    print(resultado)

calcular_iva(100)
print("----------------------------------------------------------------------------")

"""
4. Listas y Diccionarios:
Crea una lista llamada empleados con los nombres "Ana", "Carlos", "María" y
"Luis".
Añade un nuevo empleado llamado "Pedro" a la lista.
Crea un diccionario llamado info_empleado con las
claves nombre, edad y departamento, y asígnales valores correspondientes.
Imprime el valor asociado a la clave departamento.
"""
empleados=["Ana", "Carlos", "María", "Luis"]

empleados.append("Pedro")

info_empleados={"nombre":"Ana",
                "edad":25,
                "departamento":"ventas"
                }

print(info_empleados["departamento"])

print("----------------------------------------------------------------------------")

""" 
5. Programación Orientada a Objetos:
Define una clase llamada Producto con los atributos nombre, precio y cantidad.
Crea un método llamado calcular_total que devuelva el precio total del
producto (precio * cantidad).
Crea métodos para aumentar/disminuir la cantidad.

Crea una instancia de la clase Producto y llama al método calcular_total.
Crea una instancia de la clase Producto y llama al método aumentar_cantidad.
Crea una instancia de la clase Producto y llama al método disminuir_cantidad.
"""
class Producto:
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def calcular_total(self):
        total = self.precio * self.cantidad
        print("El total del actual es:", total)

    def aumentar_cantidad(self, añadir):
        self.cantidad += añadir
        print(str(añadir) + " unidades de " + self.nombre + " se han añadido. Ahora hay " + str(self.cantidad) + " unidades.")

    def disminuir_cantidad(self, restar):
            self.cantidad -= restar
            print(str(restar) + " unidades de " + self.nombre + " se han eliminado. Ahora hay " + str(self.cantidad) + " unidades.")


producto1 = Producto("cereales", 4, 10)
producto1.calcular_total()

producto1.aumentar_cantidad(4)
producto1.disminuir_cantidad(7)

print("----------------------------------------------------------------------------")

""" 
6. Manejo de Archivos:
o Crea un archivo de texto llamado empleados.txt y escribe en él los nombres de
los empleados de la lista empleados.
o Lee el archivo empleados.txt e imprime su contenido.
o Lee un archivo CSV que contenga datos de productos (nombre, precio,
cantidad) y crea una lista de objetos Producto a partir de esos datos.
"""
import csv

with open("empleados.txt", "r") as archivo:
    empleados = [elemento.strip() for elemento in archivo]
print(empleados)

productos = []
with open("archivo.csv", "r") as archivo:
    lector = csv.DictReader(archivo)
    for fila in lector:
        productos.append(fila)
print(productos)



print("----------------------------------------------------------------------------")
