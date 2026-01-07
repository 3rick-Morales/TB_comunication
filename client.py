import Pyro4

def menu():
    print("\n===== MENÚ DEL INVENTARIO =====")
    print("1. Agregar producto")
    print("2. Obtener producto")
    print("3. Actualizar stock")
    print("4. Listar productos")
    print("5. Eliminar producto")
    print("0. Salir")
    return input("Seleccione una opción: ")

def main():
    # Conectarse al Nameserver
    ns = Pyro4.locateNS(host="172.17.44.163")

    # Obtener referencia al servicio
    uri = ns.lookup("inventario")
    servidor = Pyro4.Proxy(uri)

    print("Conectado al servicio de inventario.")

    while True:
        opcion = menu()

        if opcion == "1":
            id = int(input("ID del producto: "))
            nombre = input("Nombre: ")
            stock = int(input("Stock inicial: "))
            print(servidor.agregar_producto(id, nombre, stock))

        elif opcion == "2":
            id = int(input("ID del producto: "))
            print(servidor.obtener_producto(id))

        elif opcion == "3":
            id = int(input("ID del producto: "))
            nuevo_stock = int(input("Nuevo stock: "))
            print(servidor.actualizar_stock(id, nuevo_stock))

        elif opcion == "4":
            print("Productos actuales:")
            productos = servidor.listar_productos()
            for p in productos:
                print(p)

        elif opcion == "5":
            id = int(input("ID del producto: "))
            print(servidor.eliminar_producto(id))

        elif opcion == "0":
            print("Saliendo del cliente…")
            break

        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
