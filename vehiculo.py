# Proyecto Final POO - Grupo 8: Taller mecánico
# Integrantes:
#   - Johnny Alexander Vargas Quinde
#   Erick Valentino Arias Almeida
#   Ashley Ximena Lino Bozada
#   Ricardo Xavier Zapata Alarcon

from cliente import Cliente


class Vehiculo:
    """Vehículo que ingresa al taller."""

    def __init__(self, placa, marca, modelo, kilometraje, propietario):
        self._placa = placa.upper()
        self._marca = marca
        self._modelo = modelo
        self._kilometraje = 0
        self.kilometraje = kilometraje
        self._propietario = propietario

    @property
    def placa(self):
        return self._placa

    @property
    def marca(self):
        return self._marca

    @property
    def modelo(self):
        return self._modelo

    @property
    def propietario(self):
        return self._propietario

    @property
    def kilometraje(self):
        return self._kilometraje

    @kilometraje.setter
    def kilometraje(self, valor):
        if valor < self._kilometraje:
            raise ValueError("El kilometraje no puede disminuir ni ser negativo.")
        self._kilometraje = valor

    def mostrar_informacion(self):
        return (f"Vehículo: {self.marca} {self.modelo} | Placa: {self.placa} | "
                f"{self.kilometraje} km | Dueño: {self.propietario.nombre}")


if __name__ == "__main__":
    duenio = Cliente("Ana Torres", "0900000001", "0990000001")
    auto = Vehiculo("gab-1234", "Chevrolet", "Sail", 52000, duenio)
    print(auto.mostrar_informacion())
    auto.kilometraje = 52150
    print("Kilometraje actualizado:", auto.kilometraje)
    try:
        auto.kilometraje = 1000
    except ValueError as error:
        print("Error controlado:", error)
