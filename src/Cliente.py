import socket
import threading
from Protocolo_mensaje import Mensaje

class Cliente:
    def __init__(self, nombre, ip):
        self.nombre = nombre
        self.cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.cliente.connect((ip, 5555))

        # Creo un objeto protocolo mensaje para poder enviarlos
        self.protocolo_mensaje = Mensaje

        # Envia el nombre al servidor
        self.cliente.send(self.nombre.encode())

    def escuchar(self):
        while True:
            try:
                mensaje = self.cliente.recv(1024).decode()
                # Procesa el mensaje
                if self.detectar_mensaje_recibido(mensaje):
                    break

            except:
                # En caso de error, se cierra el socket
                self.cerrar_conexion("\nError de conexión.")
                break

    def cerrar_conexion(self, mensaje):
        self.mostrar_mensaje(mensaje, final=True)
        threading.Event().set()
        self.cliente.close()

    # Detecta el tipo de mensaje que se ha enviado
    def detectar_mensaje_recibido(self, mensaje):
        if mensaje == f"Se ha expulsado a {self.nombre}":
            self.cerrar_conexion(f"\033[1;31m Te han expulsado del servidor. \033[0m")
            return True

        # Si el mensaje es salir, el usuario se desconecta
        elif mensaje.endswith("cerrando servidor"):
            self.cerrar_conexion(f"\033[1;31m El servidor se ha cerrado \033[0m")
            return True

        elif not mensaje:
            self.cerrar_conexion(f"\033[1;31m Saliendo... \033[0m")
            return True

        else:
            self.mostrar_mensaje(mensaje)
            return False

    @staticmethod
    def mostrar_mensaje(mensaje, final=False):
        print("\r", end="")
        print("\n\r" + mensaje)
        if(not final):
            print("> ", end="", flush=True)

    def enviar(self):
        while True:
            # Recoge el mensaje
            mensaje = input("> ")

            if self.detectar_mensaje_enviado(mensaje):
                break

            # Si no, envia la información al servidor
            self.cliente.send(f"{self.nombre}: {mensaje}".encode())

    def detectar_mensaje_enviado(self, mensaje):
        if mensaje.strip().lower() == "/salir":
            # Envia al servidor que se ha desconectado
            self.cliente.send(f"{self.nombre}: salir".encode())
            return True

        return None

    def ejecutar(self):
        # Ejecuta la función de escuchar en un hilo
        threading.Thread(target=self.enviar, daemon=True).start()

        # El hilo principal es el de enviar información
        self.escuchar()

if __name__ == "__main__":
    nombre = input("Tu nombre: ")
    ip = input("IP del servidor: ")
    Cliente(nombre, ip).ejecutar()