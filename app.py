# Importamos las funciones desde el archivo servicio
from servicio import crearProducto,mostrarProductos,buscarProducto,actualizarProducto,eliminarProducto,estadisticas,guardarArchivosCSV, cargarCSV

# definimos la funcion salir con verificacion para evitar un posible error al presionar la tecla salir
def salir():
    while True:
        opcion = input("\n\033[32m¿Seguro deseas salir del programa? si/no: \033[0m").strip().lower()
        
        if opcion == "si":
            print("\033[33mSaliste del programa.\033[0m")
            return True   # <-- True significa "sí quiero salir"
        elif opcion == "no":
            print("\033[33mVolviste al menú.\033[0m")
            return False
        else:
            print("\033[31mRespuesta inválida. Escribe si/no.\033[0m")
# Menu principal
def menu():
    while True:
        print("\n\033[42m----- MENU PRINCIPAL -----\033[0m\n")
        print("1. Agregar producto")
        print("2. Mostrar Producto")
        print("3. Buscar Producto")
        print("4. Actualizar Producto")
        print("5. Eliminar Producto")
        print("6. Estadísticas")
        print("7. Guardar Archivo CSV")
        print("8. Cargar Archivo CSV")
        print("9. Salir")

        opcion = input("\nSeleccione una opción: ")
        print()
# Opciones donde se llaman las funciones
        match opcion:
            case "1":
                crearProducto()

            case "2":
                mostrarProductos()

            case "3":
                buscarProducto()

            case "4":
                actualizarProducto()

            case "5":
                eliminarProducto()

            case "6":
                estadisticas()
            case "7":
                guardarArchivosCSV()
            case "8":
                cargarCSV()
                print("en mantenimiento")
            case "9":
                if salir():
                    break

            case _:
                print("\033[31mOpción inválida.\n\033[0m")
# Corre el programa
if __name__ == "__main__":
    menu()
