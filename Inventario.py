import os

class Producto:
    """Representa un producto individual en el inventario."""
    def __init__(self, nombre, cantidad, precio):
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        """Devuelve una representación en string del producto."""
        return f"Nombre: {self.nombre}, Cantidad: {self.cantidad}, Precio: ${self.precio:.2f}"

class Inventario:
    """Gestiona el inventario de productos, incluyendo el almacenamiento en archivos."""
    def __init__(self, nombre_archivo='inventario.txt'):
        self.nombre_archivo = nombre_archivo
        self.productos = {}
        self.cargar_inventario()

    def guardar_inventario(self):
        """Guarda el inventario actual en el archivo de texto."""
        try:
            with open(self.nombre_archivo, 'w') as f:
                for nombre, producto in self.productos.items():
                    f.write(f"{producto.nombre},{producto.cantidad},{producto.precio}\n")
            print(f" Inventario guardado exitosamente en '{self.nombre_archivo}'.")
        except PermissionError:
            print(f" Error: No se tienen permisos para escribir en el archivo '{self.nombre_archivo}'.")
        except Exception as e:
            print(f" Ocurrió un error inesperado al guardar el inventario: {e}")

    def cargar_inventario(self):
        """Carga el inventario desde el archivo al iniciar el programa."""
        try:
            if not os.path.exists(self.nombre_archivo):
                print(f"El archivo '{self.nombre_archivo}' no existe. Se creará uno nuevo al guardar un producto.")
                return

            with open(self.nombre_archivo, 'r') as f:
                for linea in f:
                    try:
                        nombre, cantidad, precio = linea.strip().split(',')
                        self.productos[nombre.strip()] = Producto(nombre.strip(), int(cantidad), float(precio))
                    except ValueError:
                        print(f" Advertencia: Línea con formato incorrecto en el archivo: '{linea.strip()}'. Ignorando.")
            print(f" Inventario cargado exitosamente desde '{self.nombre_archivo}'.")
        except FileNotFoundError:
            print(f" Error: El archivo '{self.nombre_archivo}' no se encontró.")
        except PermissionError:
            print(f" Error: No se tienen permisos para leer el archivo '{self.nombre_archivo}'.")
        except Exception as e:
            print(f"Ocurrió un error inesperado al cargar el inventario: {e}")

    def agregar_producto(self, nombre, cantidad, precio):
        """Agrega un nuevo producto o actualiza uno existente y guarda los cambios."""
        nombre_normalizado = nombre.strip().capitalize()
        if nombre_normalizado in self.productos:
            print(f" El producto '{nombre_normalizado}' ya existe. La cantidad y el precio se actualizarán.")
        self.productos[nombre_normalizado] = Producto(nombre_normalizado, cantidad, precio)
        self.guardar_inventario()
        print(f" Producto '{nombre_normalizado}' agregado/actualizado exitosamente.")

    def eliminar_producto(self, nombre):
        """Elimina un producto del inventario y guarda los cambios."""
        nombre_normalizado = nombre.strip().capitalize()
        if nombre_normalizado in self.productos:
            del self.productos[nombre_normalizado]
            self.guardar_inventario()
            print(f"🗑 Producto '{nombre_normalizado}' eliminado exitosamente.")
        else:
            print(f" Error: El producto '{nombre_normalizado}' no existe en el inventario.")

    def actualizar_producto(self, nombre, nueva_cantidad, nuevo_precio):
        """Actualiza la cantidad y/o el precio de un producto existente y guarda los cambios."""
        nombre_normalizado = nombre.strip().capitalize()
        if nombre_normalizado in self.productos:
            producto = self.productos[nombre_normalizado]
            producto.cantidad = nueva_cantidad
            producto.precio = nuevo_precio
            self.guardar_inventario()
            print(f"🔄 Producto '{nombre_normalizado}' actualizado exitosamente.")
        else:
            print(f"Error: El producto '{nombre_normalizado}' no se encontró.")

    def buscar_producto(self, nombre):
        """Busca un producto por su nombre y lo retorna."""
        return self.productos.get(nombre.strip().capitalize())

    def listar_productos(self):
        """Muestra todos los productos en el inventario."""
        if not self.productos:
            print(" El inventario está vacío.")
            return
        for producto in self.productos.values():
            print(producto)

def mostrar_menu():
    """Muestra las opciones del menú."""
    print("\n--- Sistema de Gestión de Inventarios Mejorado ---")
    print("1. Agregar/Actualizar producto")
    print("2. Eliminar producto")
    print("3. Buscar producto")
    print("4. Listar todos los productos")
    print("5. Salir")
    print("--------------------------------------------------")

def obtener_datos_producto():
    """Solicita al usuario los datos de un producto con validación de entrada."""
    nombre = input("Ingrese el nombre del producto: ").strip().capitalize()
    while True:
        try:
            cantidad = int(input("Ingrese la cantidad: "))
            precio = float(input("Ingrese el precio: "))
            return nombre, cantidad, precio
        except ValueError:
            print(" Entrada inválida. Por favor, ingrese un número para la cantidad y el precio.")

def main():
    """Función principal del programa."""
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            nombre, cantidad, precio = obtener_datos_producto()
            inventario.agregar_producto(nombre, cantidad, precio)
        elif opcion == '2':
            nombre = input("Ingrese el nombre del producto a eliminar: ").strip().capitalize()
            inventario.eliminar_producto(nombre)
        elif opcion == '3':
            nombre = input("Ingrese el nombre del producto a buscar: ").strip().capitalize()
            producto = inventario.buscar_producto(nombre)
            if producto:
                print("--- Producto encontrado ---")
                print(producto)
            else:
                print(f"El producto '{nombre}' no se encontró.")
        elif opcion == '4':
            print("--- Listado de Productos ---")
            inventario.listar_productos()
        elif opcion == '5':
            print(" Saliendo del sistema...")
            break
        else:
            print(" Opción no válida. Por favor, intente de nuevo.")

if __name__ == "__main__":
    main()