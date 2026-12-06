"""Sistema integrado - Grupo 202037696_9.

Módulo 1: detección de sobrecorriente en una subestación eléctrica.
Autor: José Eugenio Holguín Díaz.
"""

LIMITE_SOBRECORRIENTE_A = 25.0  # Umbral físico de protección (amperios)

historial_corriente_a = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000

# El conjunto se construye una sola vez: búsquedas O(1) en promedio.
lecturas_registradas = frozenset(historial_corriente_a)


def existe_valor_critico(valor_a):
    """Verifica si la lectura existe y emite alerta si es crítica.

    Args:
        valor_a: Lectura de corriente del transductor, en amperios.

    Returns:
        True si la lectura ya fue registrada en el historial.
    """
    existe = valor_a in lecturas_registradas
    if existe and valor_a > LIMITE_SOBRECORRIENTE_A:
        print(
            "ALERTA DE SOBRECORRIENTE DETECTADA EN LA SUBESTACIÓN: "
            f"{valor_a} A supera el límite de {LIMITE_SOBRECORRIENTE_A} A"
        )
    return existe


if __name__ == "__main__":
    for lectura_a in (12.8, 30.2, 99.9):
        print(lectura_a, "A ->", existe_valor_critico(lectura_a))
