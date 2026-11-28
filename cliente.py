# Proyecto Final POO - Grupo 8: Taller mecánico
# Integrantes:
#   - Johnny Alexander Vargas Quinde
#   Erick Valentino Arias Almeida
#   Ashley Ximena Lino Bozada
#   Ricardo Xavier Zapata Alarcon

class Cliente:
    """Persona propietaria de un vehículo atendido en el taller."""

    def __init__(self, nombre, cedula, telefono):
        self.nombre = nombre
        self._cedula = cedula
        self.telefono = telefono

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if valor.strip() == "":
            raise ValueError("El nombre no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def cedula(self):
        # Solo lectura: la cédula no cambia
        return self._cedula

    @property
    def telefono(self):
        return self._telefono

    @telefono.setter
    def telefono(self, valor):
        if not valor.isdigit() or len(valor) != 10:
            raise ValueError("El teléfono debe tener 10 dígitos.")
        self._telefono = valor

    def mostrar_informacion(self):
        return f"Cliente: {self.nombre} | CI: {self.cedula} | Tel: {self.telefono}"


if __name__ == "__main__":
    cliente = Cliente("Ana Torres", "0900000001", "0990000001")
    print(cliente.mostrar_informacion())
    cliente.telefono = "0980000002"
    print("Teléfono actualizado:", cliente.telefono)
    try:
        cliente.telefono = "123"
    except ValueError as error:
        print("Error controlado:", error)
