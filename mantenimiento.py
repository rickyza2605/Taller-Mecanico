# Proyecto Final POO - Grupo 8: Taller mecánico
# Integrantes:
#   - Johnny Alexander Vargas Quinde
#   Erick Valentino Arias Almeida
#   Ashley Ximena Lino Bozada
#   Ricardo Xavier Zapata Alarcon

from servicio import Servicio


class Mantenimiento(Servicio):
    """Mantenimiento preventivo: suma insumos y tiempo según el kilometraje."""

    def __init__(self, codigo, descripcion, horas_base, tarifa_hora,
                 costo_insumos, kilometraje):
        super().__init__(codigo, descripcion, horas_base, tarifa_hora)
        self.costo_insumos = costo_insumos
        self._kilometraje = kilometraje

    @property
    def costo_insumos(self):
        return self._costo_insumos

    @costo_insumos.setter
    def costo_insumos(self, valor):
        if valor < 0:
            raise ValueError("El costo de insumos no puede ser negativo.")
        self._costo_insumos = valor

    @property
    def kilometraje(self):
        return self._kilometraje

    def obtener_tipo(self):
        return "Mantenimiento"

    def calcular_tiempo(self):
        # Desde 50 000 km se agrega 1 hora de revisión
        if self.kilometraje >= 50000:
            return self.horas_base + 1
        return self.horas_base

    def calcular_costo(self):
        return super().calcular_costo() + self.costo_insumos


if __name__ == "__main__":
    mantenimiento = Mantenimiento("M001", "Cambio de aceite y filtros",
                                  1.5, 15, 38, 52000)
    print(mantenimiento.mostrar_detalle())
    try:
        mantenimiento.costo_insumos = -1
    except ValueError as error:
        print("Error controlado:", error)
