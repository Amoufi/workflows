import sys
from threading import Lock, current_thread
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from time import sleep
from random import randint

TOTAL_CLIENTES = 200

@dataclass
class Asiento:
    numero: int
    pasajero: str | None = None

def reservar_billete(asientos: list[Asiento], cerrojo: Lock) -> str:
    espera = randint(100, 300) / 1000
    sleep(espera)

    nombre_cliente = current_thread().name
    resultado = f"Lo sentimos, {nombre_cliente}, el vuelo está completo"

    with cerrojo:
        for asiento in asientos:
            if asiento.pasajero is None:
                asiento.pasajero = nombre_cliente
                resultado = f"{nombre_cliente} compró el asiento {asiento.numero}"
                break
    
    return resultado

if __name__ == "__main__":
    lista_asientos = []
    cerrojo = Lock()
    
    cantidad_asientos = int(sys.argv[1])

    for i in range(cantidad_asientos):
        lista_asientos.append(
            Asiento(numero=i+1)
        )

    with ThreadPoolExecutor(max_workers=TOTAL_CLIENTES) as ejecutor:
        futuros = []
        for _ in range(TOTAL_CLIENTES):
            futuros.append(
                ejecutor.submit(reservar_billete, lista_asientos, cerrojo)
            )
        
        for f in as_completed(futuros):
            print(f.result())

    print("\n--- LISTA FINAL DE PASAJEROS ---")
    vendidos = 0
    for asiento in lista_asientos:
        if asiento.pasajero is not None:
            print(f"Asiento {asiento.numero}: Ocupado por {asiento.pasajero}")
            vendidos += 1
            
    print(f"\nTotal asientos vendidos: {vendidos}")