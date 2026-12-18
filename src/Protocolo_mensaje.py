import json

class Mensaje:
    tipos_mensajes = {
        "ERROR": "404",
        "MSG": "101",
        "COMMAND": "102"
    }

    def formatear_json(self, accion, usuario, mensaje):
        mensaje = {
            "type": self.tipos_mensajes[accion],
            "usuario": usuario,
            "mensaje": mensaje
        }

        return json.dumps(mensaje)

    @staticmethod
    def devolver_bytes(mensaje_formateado):
        return bytes(mensaje_formateado, encoding="UTF-8")
