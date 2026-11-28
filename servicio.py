# Proyecto Final POO - Grupo 8: Taller mecánico
# Integrantes:
#   - Johnny Alexander Vargas Quinde
#   Erick Valentino Arias Almeida
#   Ashley Ximena Lino Bozada
#   Ricardo Xavier Zapata Alarcon

class Servicio:
    """Clase base de todos los servicios que ofrece el taller."""

    def __init__(self, codigo, descripcion, horas_base, tarifa_hora):
        self._codigo = codigo
        self._descripcion = descripcion
        self.horas_base = horas_base
        self.tarifa_hora = tarifa_hora

    @property
    def codigo(self):
        return self._codigo

    @property
    def descripcion(self):
        return self._descripcion

    @property
    def horas_base(self):
        return self._horas_base

    @horas_base.setter
    def horas_base(self, valor):
        if valor <= 0:
            raise ValueError("Las horas deben ser mayores que cero.")
        self._horas_base = valor

    @property
    def tarifa_hora(self):
        return self._tarifa_hora

    @tarifa_hora.setter
    def tarifa_hora(self, valor):
        if valor <= 0:
            raise ValueError("La tarifa por hora debe ser mayor que cero.")
        self._tarifa_hora = valor

    # Métodos que las subclases pueden sobrescribir (polimorfismo)
    def obtener_tipo(self):
        return "Servicio general"

    def calcular_tiempo(self):
        return self.horas_base

    def calcular_costo(self):
        return self.calcular_tiempo() * self.tarifa_hora

    def mostrar_detalle(self):
        return (f"[{self.codigo}] {self.obtener_tipo()}: {self.descripcion}\n"
                f"    Tiempo: {self.calcular_tiempo():.1f} h | "
                f"Costo: ${self.calcular_costo():.2f}")


if __name__ == "__main__":
    servicio = Servicio("S001", "Revisión de cortesía", 1, 12)
    print(servicio.mostrar_detalle())
    try:
        servicio.tarifa_hora = -5
    except ValueError as error:
        print("Error controlado:", error)
