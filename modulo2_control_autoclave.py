"""Sistema integrado - Grupo 202037696_9.

Módulo 2: control de temperatura de un autoclave de alimentos
(sensor MAX31855). Autor: José Eugenio Holguín Díaz (Tarea 2).
"""

import time

LIMITE_CRITICO_C = 130  # Por encima: parada de emergencia (°C)
MIN_ESTABLE_C = 115  # Inicio de la fase de esterilización (°C)
MAX_ESTABLE_C = 121  # Fin de la fase de esterilización (°C)
PASO_CALENTAMIENTO_C = 2  # Incremento por ciclo al calentar (°C)
PASO_ESTABLE_C = 1  # Incremento por ciclo en fase estable (°C)
PASO_ENFRIAMIENTO_C = 3  # Descenso por ciclo al enfriar (°C)
MAX_MUESTRAS = 20  # Límite de lecturas: evita el bucle infinito
T_CONVERSION_S = 0.1  # 100 ms: tiempo de conversión máx. del MAX31855


def simular_autoclave(temperatura_c=110, pausa_s=T_CONVERSION_S):
    """Simula el lazo de control del autoclave.

    Args:
        temperatura_c: Lectura inicial simulada, en °C.
        pausa_s: Pausa entre lecturas, en segundos.

    Returns:
        Tupla (muestras tomadas, estado final de sistema_activo).
    """
    sistema_activo = True
    muestra = 0
    while sistema_activo and muestra < MAX_MUESTRAS:
        muestra += 1
        print(f"[{muestra:02d}] T = {temperatura_c} °C:", end=" ")
        if temperatura_c > LIMITE_CRITICO_C:
            print("ALERTA CRÍTICA: Parada de emergencia")
            sistema_activo = False
        elif temperatura_c < MIN_ESTABLE_C:
            print("Estado: Calentando autoclave")
            temperatura_c += PASO_CALENTAMIENTO_C
        elif MIN_ESTABLE_C <= temperatura_c <= MAX_ESTABLE_C:
            print("Estado: Fase estable de esterilización")
            temperatura_c += PASO_ESTABLE_C
        else:
            print("Estado: Enfriamiento activo")
            temperatura_c -= PASO_ENFRIAMIENTO_C
        time.sleep(pausa_s)
    print(f"Fin: {muestra} muestras, activo = {sistema_activo}")
    return muestra, sistema_activo


if __name__ == "__main__":
    simular_autoclave(110)
    simular_autoclave(132)
