import json
import csv

# Archivo JSON donde donde se guardan o se cargan los datos 
archivoProductos = "productos.json"

# Inicializa el archivo JSON
# Se crea la funcion, se maneja errores con try except, se llama el open con el with para una apertura y cierre de manera segura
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
        # Carga los productos con la funcion abrirArchivo()
        productos = abrirArchivo()

        # Pedimos los valores a guardar en el archivo JSON O CSV
        nombre = input("Ingrese su producto: ")
        precio = input("Ingrese su precio: ")
        cantidad = input("Ingrese su cantidad: ")
        
        # le creamos un id autoincremental a cada producto
        idProducto = int(len(productos) + 1)
        productos[idProducto] = {
            "Nombre": nombre,
            "Precio": precio,
            "Cantidad": cantidad
        }

        # Guardamos los datos 
        guardar(productos)
        print("Producto guardado exitosamente")
        
        # Preguntamos al usuario si quiere seguir agregando mas productos
        opcion = input("Deseas agregar mas productos? si / no: ").lower()
        if opcion == 'si':
            print("continua")
        else:
            print("ok, saliendo al menu")
            break

        
    
# Mostrar productos 
def mostrarProductos():
    # Carga los productos con la funcion abrirArchivo()
    productos = abrirArchivo()
    if not productos:
        print("No hay productos aún para mostrar.\n")
        return
    # Mostramos los productos guardados
    for idProducto, info in productos.items():
        print(f"ID: {idProducto}")
        print(f"Nombre: {info['Nombre']}")
        print(f"Precio: {info['Precio']}")
        print(f"Cantidad: {info['Cantidad']}\n")
        
        
# buscar producto          
def buscarProducto():
    while True:
        # Carga los productos con la funcion abrirArchivo()
        productos = abrirArchivo()

        if not productos:
            print("No hay productos guardados.\n")
            return None
        # Pedimos al usuario que productos desea buscar
        productoBuscar = input("Ingrese el producto a buscar: ").strip().lower()

        # Validamos que si haya un valor y que coincida con lo ingresado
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
        # Preguntamos si quiere seguir buscando productos
        opcion = input("¿Desea buscar otro producto? si / no: ").strip().lower()
        if opcion != "si":
            print("saliste al menu\n")
            break
        

# Actualizar producto
def actualizarProducto():
    while True:
        # Carga los productos con la funcion abrirArchivo()
        productos = abrirArchivo()

        if not productos:
            print("No hay productos para actualizar.\n")
            return
        # Ingresa el producto a modificar
        productoBuscar = input("Ingrese el nombre del producto a actualizar: ").strip().lower()
        # Obtenemos la informacion de los productos y los mostramos
        for idProducto, info in productos.items():
            if info["Nombre"].lower() == productoBuscar:

                print("\nProducto encontrado:")
                print(f"ID: {idProducto}")
                print(f"Nombre actual: {info['Nombre']}")
                print(f"Precio actual: {info['Precio']}")
                print(f"Cantidad actual: {info['Cantidad']}")

                # Pedimos las nuevos valores a ingresar ya despues de haberlos listado
                actualizarNombre = input("\nIngrese el nombre: ").strip()
                actualizarPrecio = input("Ingrese el precio: ").strip()
                actualizarCantidad = input("Ingrese la cantidad: ").strip()

                # Tomamos los valores que ingresamos, llamamos los valores anteriores y los reemplazamos con los nuevos
                if actualizarNombre:
                    info["Nombre"] = actualizarNombre
                if actualizarPrecio:
                    info["Precio"] = actualizarPrecio
                if actualizarCantidad:
                    info["Cantidad"] = actualizarCantidad
                # Guardamos todo
                productos[idProducto] = info
                guardar(productos)

                print("\nEl producto se actualizo correctamente.\n")
                break
        else:
            print("\nProducto no encontrado.\n")
        # Preguntamos si se quiere realizar un nuevo cambio
        opcion = input("¿Desea hacer otro cambio? si / no: ").strip().lower()
        if opcion == "si":
            print()
        else:
            print("regresaste al menu\n")
            break
     
        
# Eliminar producto
def eliminarProducto():
    # Carga los productos con la funcion abrirArchivo()
    productos = abrirArchivo()

    if not productos:
        print("No hay productos para eliminar.\n")
        return
    # Con el nombre llamos el producto a eliminar
    productoEliminar = input("Ingresa el nombre del producto a eliminar: ").strip().lower()
    # listamos el producto buscado
    for idProducto, info in productos.items():
        if info['Nombre'].lower() == productoEliminar:
            print("\nProducto encontrado:")
            print(f"ID: {idProducto}")
            print(f"Nombre: {info['Nombre']}")
            print(f"Precio: {info['Precio']}")
            print(f"Cantidad: {info['Cantidad']}\n")
            # Confirmamos si deseamos eliminar o no
            confirmar = input("¿Deseas eliminar este producto? si / no: ").strip().lower()
            if confirmar != "si":
                print("Cancelado.\n")
                return
            # Guardamos todo
            del productos[idProducto]
            guardar(productos)

            print("Producto eliminado correctamente.\n")
            return  

    print("Producto no encontrado.\n")
    


# Estadisticas
def estadisticas():
    # Carga los productos con la funcion abrirArchivo()
    productos = abrirArchivo()
    
    if not productos:
        print("No hay productos para hacer estadísticas.\n")
        return
    
    print("\n---- ESTADÍSTICAS DEL INVENTARIO ----\n")
    # Definimos varibales a sumar u operar
    unidadesTotales = 0
    valorTotalInventario = 0
    # Esta funcion lambda calcula el valor total de cada producto
    subtotal = lambda valor: float(valor["Precio"]) * int(valor["Cantidad"])
    # Recorremos los productos y hacemos los calculos
    for producto in productos.values():
        unidadesTotales += int(producto["Cantidad"])
        valorTotalInventario += subtotal(producto)
    #Buscamos el producto mas costoso que hay guardado y el que mas stock tenga
    productoMasCostoso = max(productos.values(), key=lambda valor: valor["Precio"])
    productoMayorStock = max(productos.values(), key=lambda  valor: valor["Cantidad"])
    # Mostramos los valores ya calculados
    print(f"Cantidad total de unidades en inventario: {unidadesTotales}")
    print(f"Valor total del inventario: ${valorTotalInventario}")
    print(f"Producto más costoso: '{productoMasCostoso['Nombre']}'\nPrecio unitario: ${productoMasCostoso['Precio']}")
    print(f"Producto con mayor stock: '{productoMayorStock['Nombre']}'\nCantidad: {productoMayorStock['Cantidad']}")
    


# guardar archivo csv / jason / txt
def guardarCSV(productos, ruta, header=True):
    # Definimos la funcion con los parametros de nuestros productos, la ruta y si queremos las cabeceras
    productos = abrirArchivo()
    if not productos:
        print("No hay productos para guardar en el archivo CSV / json.\n")
        return
    # Abrir el archivo con permisos de escritura, Crear un escritor CSV. Escribir el encabezado si corresponde.
    # Escribir cada producto en el archivo.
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
    # no tienes permisos para escribir.
    except PermissionError:
        print(f"Error: No tienes permisos para escribir en la ruta: {ruta}\n")
    # problemas del sistema (ruta inválida, archivo en uso, etc.)
    except OSError as error:
        print(f"Error de escritura: {error}\n")
    # cualquier otro error inesperado
    except Exception as error:
        print(f"Ocurrió un error inesperado: {error}\n")


# Funcion aparte para guardar archivo CSV
def guardarArchivosCSV():
    productos = abrirArchivo()
    # validamos que si haya o no valores en el archivo y definimos la ruta con el nombre a guardar
    if not productos:
        print("No hay productos para guardar en CSV.\n")
    else:
        ruta = "inventario.csv"
        guardarCSV(productos, ruta)
        
        
