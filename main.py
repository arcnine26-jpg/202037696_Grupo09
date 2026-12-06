"""Sistema integrado de supervisión industrial - Grupo 202037696_9.

Integra en un solo programa los módulos de las Tareas 2, 3 y 4.
Autor: José Eugenio Holguín Díaz.
"""

from modulo1_sobrecorriente import existe_valor_critico
from modulo2_control_autoclave import simular_autoclave
from modulo3_registros_mpu6050 import (
    consultar_registros,
    mostrar,
    registro_mpu,
)


def main():
    """Ejecuta una demostración de los tres módulos."""
    print("=== Módulo 1: sobrecorriente en subestación ===")
    for lectura_a in (12.8, 30.2):
        print(f"{lectura_a} A registrada:",
              existe_valor_critico(lectura_a))

    print("\n=== Módulo 2: autoclave de alimentos (MAX31855) ===")
    simular_autoclave(110, pausa_s=0)

    print("\n=== Módulo 3: registros del MPU6050 ===")
    for clave, datos in registro_mpu.items():
        mostrar(clave, datos)
    respuesta = input("¿Abrir la consulta interactiva? (s/n): ")
    if respuesta.strip().lower() == "s":
        consultar_registros()


if __name__ == "__main__":
    main()
