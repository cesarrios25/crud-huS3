import json
import csv
import os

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

# funcion para generar id unicos y asi evitar repetir o duplicar ids
def generarID(productos):
    if not productos:
        return 1
    return max(int(indice) for indice in productos.keys()) + 1


# crear nuevos productos  
def crearProducto():
    while True:
        # Carga los productos con la funcion abrirArchivo()
        productos = abrirArchivo()

        # Pedimos los valores a guardar en el archivo JSON O CSV
        nombre = input("\n\033[32mIngrese su producto: \033[0m")
        precio = input("\033[32mIngrese su precio: \033[0m")
        cantidad = input("\033[32mIngrese su cantidad: \033[0m")
        
        # le creamos un id autoincremental a cada producto
        idProducto = generarID(productos)
        productos[idProducto] = {
            "Nombre": nombre,
            "Precio": precio,
            "Cantidad": cantidad
        }

        # Guardamos los datos 
        guardar(productos)
        print("\033[33mProducto guardado exitosamente\033[0m")
        
        # Preguntamos al usuario si quiere seguir agregando mas productos
        opcion = input("\n\033[32mDeseas agregar mas productos? si / no: \033[0m").lower()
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
        print("\033[31mNo hay productos aún para mostrar.\033[0m\n")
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
            print("\033[31mNo hay productos guardados.\033[0m\n")
            return None
        # Pedimos al usuario que productos desea buscar
        productoBuscar = input("\n\033[32mIngrese el producto a buscar: \033[0m").strip().lower()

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
            print("\033[31mProducto no encontrado\033[0m\n")
        # Preguntamos si quiere seguir buscando productos
        opcion = input("\033[32m¿Desea buscar otro producto? si / no: \033[0m").strip().lower()
        if opcion != "si":
            print("saliste al menu\n")
            break
        

# Actualizar producto
def actualizarProducto():
    while True:
        # Carga los productos con la funcion abrirArchivo()
        productos = abrirArchivo()

        if not productos:
            print("\033[31mNo hay productos para actualizar.\033[0m\n")
            return
        # Ingresa el producto a modificar
        productoBuscar = input("\n\033[32mIngrese el nombre del producto a actualizar: \033[0m").strip().lower()
        # Obtenemos la informacion de los productos y los mostramos
        for idProducto, info in productos.items():
            if info["Nombre"].lower() == productoBuscar:

                print("\n\033[33mProducto encontrado: \033[0m")
                print(f"ID: {idProducto}")
                print(f"Nombre actual: {info['Nombre']}")
                print(f"Precio actual: {info['Precio']}")
                print(f"Cantidad actual: {info['Cantidad']}")

                # Pedimos las nuevos valores a ingresar ya despues de haberlos listado
                actualizarNombre = input("\n\033[32mIngrese el nombre: \033[0m").strip()
                actualizarPrecio = input("\033[32mIngrese el precio: \033[0m").strip()
                actualizarCantidad = input("\033[32mIngrese la cantidad: \033[0m").strip()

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

                print("\n\033[33mEl producto se actualizo correctamente.\033[0m\n")
                break
        else:
            print("\n\033[33mProducto no encontrado.\033[0m\n")
        # Preguntamos si se quiere realizar un nuevo cambio
        opcion = input("\n\033[32m¿Desea hacer otro cambio? si / no: \033[0m").strip().lower()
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
        print("\033[31mNo hay productos para eliminar.\033[0m\n")
        return
    # Con el nombre llamos el producto a eliminar
    productoEliminar = input("\n\033[32mIngresa el nombre del producto a eliminar: \033[0m").strip().lower()
    # listamos el producto buscado
    for idProducto, info in productos.items():
        if info['Nombre'].lower() == productoEliminar:
            print("\n\033[33mProducto encontrado:\033[0m")
            print(f"ID: {idProducto}")
            print(f"Nombre: {info['Nombre']}")
            print(f"Precio: {info['Precio']}")
            print(f"Cantidad: {info['Cantidad']}\n")
            # Confirmamos si deseamos eliminar o no
            confirmar = input("\n\033[32m¿Deseas eliminar este producto? si / no: \033[0m").strip().lower()
            if confirmar != "si":
                print("Cancelado.\n")
                return
            # Guardamos todo
            del productos[idProducto]
            guardar(productos)

            print("\033[33mProducto eliminado correctamente.\033[0m\n")
            return  

    print("\033[33mProducto no encontrado.\033[0m\n")
    


# Estadisticas
def estadisticas():
    # Carga los productos con la funcion abrirArchivo()
    productos = abrirArchivo()
    
    if not productos:
        print("\033[31mNo hay productos para hacer estadísticas.\033[0m\n")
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
    


# Variable global que guardará el nombre del archivo que se está usando actualmente.
archivoActual = None
# funcion guardar archivo csv / jason / txt, con parametros que traen nuestros productos y decir que escriba los encabezados la primera vez.
def guardarCSV(productos, header=True):
    # variable global que modificaremos dentro de esta funcion, asi la primera vez pregunta donde guardar, y las otras veces guarda ya en el archivo seleccionado.
    global archivoActual

    if not productos:
        print("\033[31mNo hay productos para guardar.\033[0m\n")
        return

    # Si nunca se ha cargado un CSV, guardar en uno por defecto
    if archivoActual is None:
        archivoActual = "inventario.csv"

    try:
        with open(archivoActual, "w", newline="", encoding="utf-8") as archivo:
            writer = csv.writer(archivo)

            if header:
                writer.writerow(["ID", "Nombre", "Precio", "Cantidad"])

            for idProducto, info in productos.items():
                writer.writerow([
                    idProducto,
                    info["Nombre"],
                    info["Precio"],
                    info["Cantidad"]
                ])

        print(f"\n\033[33mProductos guardados exitosamente en: {archivoActual}\033[0m\n")

    except Exception as error:
        print(f"\033[31mError al guardar archivo CSV: {error}\033[0m\n")


# # Funcion aparte para guardar archivo CSV
def guardarArchivosCSV():
    # taremos los archivos guardados
    productos = abrirArchivo()

    if not productos:
        print("\033[31mNo hay productos para guardar en CSV.\033[0m\n")
        return
    # Guardamos en productos
    guardarCSV(productos)

              
# Variable global para recordar qué archivo CSV se cargó sino trae none porque no s eha cargado nada.
archivoActual = None
# Funcion de cargar archivos csv
def cargarCSV():
    # variable global que modificaremos dentro de esta funcion, cuando el programa pregunte que archivo quieres cargar, se guarda en esta variable.
    global archivoActual
    productos = abrirArchivo()

    # Buscar archivos CSV en la carpeta 
    archivos = [f for f in os.listdir() if f.endswith(".csv")]

    if len(archivos) == 0:
        print("\n\033[31mNo hay archivos CSV en el directorio.\033[0m\n")
        return productos

    # Mostrar archivos encontrados
    print("\n\033[33mArchivos CSV disponibles:\033[0m")
    for i, archivo in enumerate(archivos, start=1):
        print(f"{i}. {archivo}")

    # Preguntar cuál archivo cargar 
    while True:
        try:
            opcion = int(input("\n\033[32mSeleccione el archivo a cargar (número): \033[0m"))
            if 1 <= opcion <= len(archivos):
                nombreArchivo = archivos[opcion - 1]
                archivoActual = nombreArchivo  # <<< Guardamos el archivo elegido
                break
            else:
                print("\033[31mNúmero fuera de rango.\033[0m")
        except ValueError:
            print("\033[32mIngrese un número válido.\033[0m")

    # Preguntar si reemplazar o fusionar
    print("\n\033[33m¿Qué desea hacer con los datos del archivo?\033[0m")
    print("\n\033[33m1. Reemplazar inventario actual\033[0m")
    print("\033[33m2. Fusionar con el inventario existente\033[0m")

    while True:
        opcionUsuario = input("\n\033[32mSeleccione 1 o 2: \033[0m").strip()
        if opcionUsuario in ("1", "2"):
            break
        print("\033[31mOpción inválida.\033[0m")

    # Al elegir reemplazar se limpia el inventario antes de cargar
    if opcionUsuario == "1":
        productos = {}
        print("\n\033[33mInventario reemplazado.\033[0m\n")
    else:
        print("\n\033[33mFusionando inventario...\033[0m\n")

    # Cargar archivo CSV seleccionado 
    try:
        with open(nombreArchivo, newline="", encoding="utf-8") as archivo:
            lector = csv.reader(archivo)
            next(lector, None)  

            for fila in lector:
                if len(fila) != 4:
                    continue

                idProducto = fila[0]
                nombre = fila[1]
                precio = float(fila[2])
                cantidad = int(fila[3])

                productos[idProducto] = {
                    "Nombre": nombre,
                    "Precio": precio,
                    "Cantidad": cantidad
                }

        print(f"\033[33mArchivo '{nombreArchivo}' cargado correctamente.\033[0m\n")

    except Exception as e:
        print(f"\033[31mError al cargar el archivo: {e}\033[0m")

    return productos
  