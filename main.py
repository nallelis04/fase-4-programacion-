from clientes import Cliente
from servicios import ReservaSala, AlquilerEquipo, AsesoriaEspecializada
from reservas import Reserva


def registrar_log(mensaje):
    with open("logs.txt", "a", encoding="utf-8") as archivo:
        archivo.write(mensaje + "\n")


try:

    cliente1 = Cliente("María López", "12345", "3001112233")
    cliente2 = Cliente("Juan Pérez", "67890", "3005558877")

    servicio1 = ReservaSala("Sala de juntas", 100)
    servicio2 = AlquilerEquipo("Video Beam", 80)
    servicio3 = AsesoriaEspecializada("Consultoría", 120)

    reserva1 = Reserva(cliente1, servicio1, 2)
    reserva2 = Reserva(cliente2, servicio2, 1)
    reserva3 = Reserva(cliente1, servicio3, 3)

    reserva1.confirmar()
    reserva2.confirmar()
    reserva3.confirmar()

    print(reserva1.mostrar_reserva())
    print(reserva2.mostrar_reserva())
    print(reserva3.mostrar_reserva())

    registrar_log("Reservas registradas correctamente")

except Exception as e:
    registrar_log(f"Error encontrado: {str(e)}")
    print("Se presentó un error:", e)

finally:
    registrar_log("Fin de ejecución del sistema")
    