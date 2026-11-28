# Proyecto Final POO - Grupo 8: Taller mecánico
# Integrantes:
#   - Johnny Alexander Vargas Quinde
#   Erick Valentino Arias Almeida
#   Ashley Ximena Lino Bozada
#   Ricardo Xavier Zapata Alarcon

from cliente import Cliente
from vehiculo import Vehiculo
from servicio import Servicio
from mantenimiento import Mantenimiento
from diagnostico import Diagnostico


class OrdenTrabajo:
    """Agrupa los servicios que se realizan a un vehículo."""

    IVA = 0.15

    def __init__(self, numero, vehiculo):
        self._numero = numero
        self._vehiculo = vehiculo
        self._servicios = []

    @property
    def numero(self):
        return self._numero

    @property
    def vehiculo(self):
        return self._vehiculo

    @property
    def servicios(self):
        # Se entrega una copia para proteger la lista original
        return list(self._servicios)

    def agregar_servicio(self, servicio):
        if not isinstance(servicio, Servicio):
            raise TypeError("Solo se pueden agregar objetos de tipo Servicio.")
        self._servicios.append(servicio)

    def calcular_tiempo_total(self):
        total = 0
        for servicio in self._servicios:
            total += servicio.calcular_tiempo()   # llamada polimórfica
        return total

    def calcular_subtotal(self):
        total = 0
        for servicio in self._servicios:
            total += servicio.calcular_costo()    # llamada polimórfica
        return total

    def calcular_total(self):
        return self.calcular_subtotal() * (1 + self.IVA)

    def mostrar_resumen(self):
        print("=" * 60)
        print(f"ORDEN DE TRABAJO N.° {self.numero}")
        print(f"Cliente: {self.vehiculo.propietario.nombre}")
        print(f"Vehículo: {self.vehiculo.marca} {self.vehiculo.modelo} "
              f"({self.vehiculo.placa})")
        print("-" * 60)
        for servicio in self._servicios:
            print(servicio.mostrar_detalle())     # llamada polimórfica
        print("-" * 60)
        print(f"Tiempo total estimado: {self.calcular_tiempo_total():.1f} h")
        print(f"Subtotal: ${self.calcular_subtotal():.2f}")
        print(f"IVA 15%:  ${self.calcular_subtotal() * self.IVA:.2f}")
        print(f"TOTAL:    ${self.calcular_total():.2f}")
        print("=" * 60)


if __name__ == "__main__":
    duenio = Cliente("Ana Torres", "0900000001", "0990000001")
    auto = Vehiculo("gab-1234", "Chevrolet", "Sail", 52000, duenio)
    orden = OrdenTrabajo(1, auto)
    orden.agregar_servicio(Mantenimiento("M001", "Cambio de aceite y filtros",
                                         1.5, 15, 38, auto.kilometraje))
    orden.agregar_servicio(Diagnostico("D001", "Revisión de luz check engine",
                                       1, 20, True))
    orden.mostrar_resumen()
