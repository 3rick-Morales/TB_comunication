import Pyro4
import json
import threading
import os
import time

@Pyro4.expose
class InventarioServicio:
    def __init__(self, archivo="inventario.json"):
        self.archivo = archivo
        self.lock = threading.Lock()
        self.inventario = self.cargar()

    # ------------------------
    # Gestión de persistencia
    # ------------------------
    def cargar(self):
        if not os.path.exists(self.archivo):
            return []
        with open(self.archivo, "r") as f:
            return json.load(f)

    def guardar(self):
        with open(self.archivo, "w") as f:
            json.dump(self.inventario, f, indent=4)

    # ------------------------
    # Métodos obligatorios
    # ------------------------
    def agregar_producto(self, id, nombre, stock):
        with self.lock:
            print(f"[SERVER] Cliente entró a agregar_producto con ID={id}")
            time.sleep(10)
            print(f"[SERVER] Cliente terminó agregar_producto con ID={id}")

            for p in self.inventario:
                if p["id"] == id:
                    return "ERROR: Producto ya existe."

            nuevo = {"id": id, "nombre": nombre, "stock": stock}
            self.inventario.append(nuevo)
            self.guardar()
            return "✔ Producto agregado."

    def obtener_producto(self, id):
        with self.lock:
            for p in self.inventario:
                if p["id"] == id:
                    return p
            return "No encontrado."

    def actualizar_stock(self, id, nuevo_stock):
        with self.lock:
            for p in self.inventario:
                if p["id"] == id:
                    p["stock"] = nuevo_stock
                    self.guardar()
                    return "✔ Stock actualizado."
            return "No encontrado."

    def listar_productos(self):
        with self.lock:
            return self.inventario

    def eliminar_producto(self, id):
        with self.lock:
            for p in self.inventario:
                if p["id"] == id:
                    self.inventario.remove(p)
                    self.guardar()
                    return "✔ Producto eliminado."
            return "No encontrado."


def main():
    daemon = Pyro4.Daemon(host="172.17.44.163")   # tu IP
    ns = Pyro4.locateNS(host="172.17.44.163")

    uri = daemon.register(InventarioServicio())
    ns.register("inventario", uri)

    print("Servidor inventario SERVICIO listo y registrado como 'inventario'")
    daemon.requestLoop()


if __name__ == "__main__":
    main()
