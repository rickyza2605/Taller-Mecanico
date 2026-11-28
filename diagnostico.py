# Proyecto Final POO - Grupo 8: Taller mecánico
# Integrantes:
#   - Johnny Alexander Vargas Quinde
#   Erick Valentino Arias Almeida
#   Ashley Ximena Lino Bozada
#   Ricardo Xavier Zapata Alarcon

from servicio import Servicio


class Diagnostico(Servicio):
    """Diagnóstico: puede incluir escáner automotriz con recargo."""

    RECARGO_ESCANER = 20

    def __init__(self, codigo, descripcion, horas_base, tarifa_hora,
                 usa_escaner):
        super().__init__(codigo, descripcion, horas_base, tarifa_hora)
        self.usa_escaner = usa_escaner

    @property
    def usa_escaner(self):
        return self._usa_escaner

    @usa_escaner.setter
    def usa_escaner(self, valor):
        if not isinstance(valor, bool):
            raise ValueError("usa_escaner debe ser True o False.")
        self._usa_escaner = valor

    def obtener_tipo(self):
        return "Diagnóstico"

    def calcular_tiempo(self):
        # El escaneo añade media hora
        if self.usa_escaner:
            return self.horas_base + 0.5
        return self.horas_base

    def calcular_costo(self):
        costo = super().calcular_costo()
        if self.usa_escaner:
            costo += self.RECARGO_ESCANER
        return costo


if __name__ == "__main__":
    diagnostico = Diagnostico("D001", "Revisión de luz check engine",
                              1, 20, True)
    print(diagnostico.mostrar_detalle())
    diagnostico.usa_escaner = False
    print("Sin escáner:")
    print(diagnostico.mostrar_detalle())
