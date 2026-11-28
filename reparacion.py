# Proyecto Final POO - Grupo 8: Taller mecánico
# Integrantes:
#   - Johnny Alexander Vargas Quinde
#   Erick Valentino Arias Almeida
#   Ashley Ximena Lino Bozada
#   Ricardo Xavier Zapata Alarcon

from servicio import Servicio


class Reparacion(Servicio):
    """Reparación: el tiempo depende de la complejidad y suma repuestos."""

    FACTORES = {"baja": 1.0, "media": 1.5, "alta": 2.0}

    def __init__(self, codigo, descripcion, horas_base, tarifa_hora,
                 costo_repuestos, complejidad):
        super().__init__(codigo, descripcion, horas_base, tarifa_hora)
        self.costo_repuestos = costo_repuestos
        self.complejidad = complejidad

    @property
    def costo_repuestos(self):
        return self._costo_repuestos

    @costo_repuestos.setter
    def costo_repuestos(self, valor):
        if valor < 0:
            raise ValueError("El costo de repuestos no puede ser negativo.")
        self._costo_repuestos = valor

    @property
    def complejidad(self):
        return self._complejidad

    @complejidad.setter
    def complejidad(self, valor):
        if valor.lower() not in self.FACTORES:
            raise ValueError("La complejidad debe ser baja, media o alta.")
        self._complejidad = valor.lower()

    def obtener_tipo(self):
        return "Reparación"

    def calcular_tiempo(self):
        return self.horas_base * self.FACTORES[self.complejidad]

    def calcular_costo(self):
        return super().calcular_costo() + self.costo_repuestos


if __name__ == "__main__":
    reparacion = Reparacion("R001", "Cambio de pastillas de freno",
                            2, 18, 45, "media")
    print(reparacion.mostrar_detalle())
    try:
        reparacion.complejidad = "extrema"
    except ValueError as error:
        print("Error controlado:", error)
