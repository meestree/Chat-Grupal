import json

class Mensaje:
    tipos_mensajes = {
        "404": "ERROR",
        "101": "MSG",
        "102": "COMMAND"
    }

    def formatear_json(self, accion, usuario, mensaje):
        mensaje = {
            "type": accion,
            "usuario": usuario,
            "mensaje": mensaje
        }

        return json.dumps(mensaje)

    def devolver_bytes(self, mensaje_formateado):
        return bytes(mensaje_formateado, encoding="UTF-8")
