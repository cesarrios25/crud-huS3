import json
import csv

archivoProductos = "productos.json"

# Inicializa el archivo JSON
def abrirArchivo():
    try:
        with open(archivoProductos, "r") as abrir:
            contenidoProductos = abrir.read().strip()
            return json.loads(contenidoProductos) if contenidoProductos else {}
    except FileNotFoundError:
        return {}
    
# Guarda los cambios en el archivo JSON
def guardar(productos):
    with open(archivoProductos, "w") as abrir:
        json.dump(productos, abrir, indent=4, ensure_ascii=False)

# crear nuevos productos  
def crearProducto():
    while True:
        productos = abrirArchivo()

        nombre = input("Ingrese su producto: ")
        precio = input("Ingrese su precio: ")
        cantidad = input("Ingrese su cantidad: ")
        
        idProducto = int(len(productos) + 1)
        productos[idProducto] = {
            "Nombre": nombre,
            "Precio": precio,
            "Cantidad": cantidad
        }
    
        guardar(productos)
        print("Producto guardado exitosamente")
        
        opcion = input("Deseas agregar mas productos? si / no: ").lower()
        if opcion == 'si':
            print("continua")
        else:
            print("ok, saliendo al menu")
            break

        
    
# Mostrar productos 
def mostrarProductos():
    productos = abrirArchivo()
    if not productos:
        print("No hay productos aún para mostrar.\n")
        return
    
    for idProducto, info in productos.items():
        print(f"ID: {idProducto}")
        print(f"Nombre: {info['Nombre']}")
        print(f"Precio: {info['Precio']}")
        print(f"Cantidad: {info['Cantidad']}\n")
        
        
# buscar producto          
def buscarProducto():
    while True:
        productos = abrirArchivo()

        if not productos:
            print("No hay productos guardados.\n")
            return None

        productoBuscar = input("Ingrese el producto a buscar: ").strip().lower()

        for idProducto, info in productos.items():
            if info['Nombre'].lower() == productoBuscar:
                print("\nProducto encontrado:")
                print(f"ID: {idProducto}")
                print(f"Nombre: {info['Nombre']}")
                print(f"Precio: {info['Precio']}")
                print(f"Cantidad: {info['Cantidad']}\n")
                break  
        else:
            print("Producto no encontrado\n")

        opcion = input("¿Desea buscar otro producto? si / no: ").strip().lower()
        if opcion != "si":
            print("saliste al menu\n")
            break
        

# Actualizar producto
def actualizarProducto():
    while True:
        productos = abrirArchivo()

        if not productos:
            print("No hay productos para actualizar.\n")
            return

        productoBuscar = input("Ingrese el nombre del producto a actualizar: ").strip().lower()

        for idProducto, info in productos.items():
            if info["Nombre"].lower() == productoBuscar:

                print("\nProducto encontrado:")
                print(f"ID: {idProducto}")
                print(f"Nombre actual: {info['Nombre']}")
                print(f"Precio actual: {info['Precio']}")
                print(f"Cantidad actual: {info['Cantidad']}")

                actualizarNombre = input("\nIngrese el nombre: ").strip()
                actualizarPrecio = input("Ingrese el precio: ").strip()
                actualizarCantidad = input("Ingrese la cantidad: ").strip()

                if actualizarNombre:
                    info["Nombre"] = actualizarNombre
                if actualizarPrecio:
                    info["Precio"] = actualizarPrecio
                if actualizarCantidad:
                    info["Cantidad"] = actualizarCantidad

                productos[idProducto] = info
                guardar(productos)

                print("\nEl producto se actualizo correctamente.\n")
                break
        else:
            print("\nProducto no encontrado.\n")

        opcion = input("¿Desea hacer otro cambio? si / no: ").strip().lower()
        if opcion == "si":
            print()
        else:
            print("regresaste al menu\n")
            break
     
        
# Eliminar producto
def eliminarProducto():
    productos = abrirArchivo()

    if not productos:
        print("No hay productos para eliminar.\n")
        return

    productoEliminar = input("Ingresa el nombre del producto a eliminar: ").strip().lower()

    for idProducto, info in productos.items():
        if info['Nombre'].lower() == productoEliminar:
            print("\nProducto encontrado:")
            print(f"ID: {idProducto}")
            print(f"Nombre: {info['Nombre']}")
            print(f"Precio: {info['Precio']}")
            print(f"Cantidad: {info['Cantidad']}\n")

            confirmar = input("¿Deseas eliminar este producto? si / no: ").strip().lower()
            if confirmar != "si":
                print("Cancelado.\n")
                return

            del productos[idProducto]
            guardar(productos)

            print("Producto eliminado correctamente.\n")
            return  

    print("Producto no encontrado.\n")
    


# Estadisticas
def estadisticas():
    productos = abrirArchivo()
    
    if not productos:
        print("No hay productos para hacer estadísticas.\n")
        return
    
    print("\n---- ESTADÍSTICAS DEL INVENTARIO ----\n")
    
    unidadesTotales = 0
    valorTotalInventario = 0
    
    subtotal = lambda valor: float(valor["Precio"]) * int(valor["Cantidad"])
    
    for producto in productos.values():
        unidadesTotales += int(producto["Cantidad"])
        valorTotalInventario += subtotal(producto)
    
    productoMasCostoso = max(productos.values(), key=lambda valor: valor["Precio"])
    
    productoMayorStock = max(productos.values(), key=lambda  valor: valor["Cantidad"])
    
    print(f"Cantidad total de unidades en inventario: {unidadesTotales}")
    print(f"Valor total del inventario: ${valorTotalInventario}")
    print(f"Producto más costoso: '{productoMasCostoso['Nombre']}'\nPrecio unitario: ${productoMasCostoso['Precio']}")
    print(f"Producto con mayor stock: '{productoMayorStock['Nombre']}'\nCantidad: {productoMayorStock['Cantidad']}")
    


# guardar archivo csv / jason / txt
def guardarCSV(productos, ruta, header=True):
    
    if not productos:
        print("No hay productos para guardar en el archivo CSV / json.\n")
        return
    
    try:
        with open(ruta, "w", newline="", encoding="utf-8") as archivo:
            writer = csv.writer(archivo, delimiter=",")
            
            if header:
                writer.writerow(["ID", "Nombre", "Precio", "Cantidad"])
            
            for idProducto, info in productos.items():
                writer.writerow([
                    idProducto,
                    info["Nombre"],
                    info["Precio"],
                    info["Cantidad"]
                ])
        
        print(f"productos guardado exitosamente en: {ruta}\n")
    
    except PermissionError:
        print(f"Error: No tienes permisos para escribir en la ruta: {ruta}\n")
    
    except OSError as error:
        print(f"Error de escritura: {error}\n")
    
    except Exception as error:
        print(f"Ocurrió un error inesperado: {error}\n")


# Funcion aparte para guardar archivo CSV
def guardarArchivosCSV():
    productos = abrirArchivo()
    
    if not productos:
        print("No hay productos para guardar en CSV.\n")
    else:
        ruta = "inventario.csv"
        guardarCSV(productos, ruta)
        
        
    