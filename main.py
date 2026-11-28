# Proyecto Final POO - Grupo 8: Taller mecánico
# Integrantes:
#   - Johnny Alexander Vargas Quinde
#   Erick Valentino Arias Almeida
#   Ashley Ximena Lino Bozada
#   Ricardo Xavier Zapata Alarcon

from cliente import Cliente
from vehiculo import Vehiculo
from mantenimiento import Mantenimiento
from reparacion import Reparacion
from diagnostico import Diagnostico
from orden_trabajo import OrdenTrabajo


def main():
    print("SISTEMA DE TALLER MECÁNICO")

    # 1. Creación de clientes y vehículos
    cliente1 = Cliente("Ana Torres", "0900000001", "0990000001")
    cliente2 = Cliente("Luis Mera", "0900000002", "0990000002")
    auto1 = Vehiculo("gab-1234", "Chevrolet", "Sail", 52000, cliente1)
    auto2 = Vehiculo("gcd-5678", "Kia", "Rio", 30500, cliente2)

    for vehiculo in [auto1, auto2]:
        print(vehiculo.propietario.mostrar_informacion())
        print(vehiculo.mostrar_informacion())

    # 2. Creación de servicios (objetos de distintas subclases)
    mantenimiento = Mantenimiento("M001", "Cambio de aceite y filtros",
                                  1.5, 15, 38, auto1.kilometraje)
    reparacion = Reparacion("R001", "Cambio de pastillas de freno",
                            2, 18, 45, "media")
    diagnostico = Diagnostico("D001", "Revisión de luz check engine",
                              1, 20, True)

    # 3. Polimorfismo: el mismo método responde distinto en cada subclase
    print("\nCATÁLOGO DE SERVICIOS")
    servicios = [mantenimiento, reparacion, diagnostico]
    for servicio in servicios:
        print(servicio.mostrar_detalle())

    # 4. Interacción entre objetos mediante órdenes de trabajo
    print()
    orden1 = OrdenTrabajo(1, auto1)
    orden1.agregar_servicio(mantenimiento)
    orden1.agregar_servicio(diagnostico)
    orden1.mostrar_resumen()

    print()
    orden2 = OrdenTrabajo(2, auto2)
    orden2.agregar_servicio(reparacion)
    orden2.mostrar_resumen()

    # 5. Encapsulamiento: los setters rechazan datos no válidos
    print("\nVALIDACIONES")
    try:
        auto1.kilometraje = 100
    except ValueError as error:
        print("Error controlado:", error)
    try:
        reparacion.complejidad = "extrema"
    except ValueError as error:
        print("Error controlado:", error)
    try:
        orden1.agregar_servicio("lavado")
    except TypeError as error:
        print("Error controlado:", error)


if __name__ == "__main__":
    main()
