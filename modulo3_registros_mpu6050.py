"""Sistema integrado - Grupo 202037696_9.

Módulo 3: mapa de registros del sensor MPU6050 (giroscopio e
inclinómetro de maquinaria pesada). Autor: José Eugenio Holguín
Díaz (Tarea 3). Datos: InvenSense (2013), Register Map Rev. 4.2.
"""

registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}

MAX_CONSULTAS = 5  # Control numérico del ciclo
MAX_LONGITUD = 20  # Tamaño máximo de la entrada
DIGITOS_HEX = "0123456789ABCDEF"


def normalizar(texto):
    """Convierte '3b', '0x3b' o '0X3B' en '0x3B'."""
    valor = texto.upper()
    if valor.startswith("0X"):
        valor = valor[2:]
    if 1 <= len(valor) <= 2 and all(
            digito in DIGITOS_HEX for digito in valor):
        return "0x" + valor.zfill(2)
    return None


def buscar_nombre(nombre):
    """Devuelve la dirección del registro con ese register_name."""
    for clave, datos in registro_mpu.items():
        nombre_registro = datos.get("register_name", "")
        if nombre_registro.upper() == nombre.upper():
            return clave
    return None


def mostrar(clave, datos):
    """Imprime los campos de un registro del MPU6050."""
    mascara = datos.get("bit_mask", 0)
    print("-" * 40)
    print(f" Dirección     : {clave} (decimal {int(clave, 16)})")
    print(" register_name :", datos.get("register_name", "N/D"))
    print(f" bit_mask      : 0x{mascara:02X} (binario {mascara:08b})")
    print(" sampling_rate :", datos.get("sampling_rate", "N/D"), "Hz")
    print("-" * 40)


def consultar_registros():
    """Ciclo interactivo de consulta segura (máximo 5 consultas)."""
    historial = []
    print("CONSULTA DE REGISTROS - SENSOR MPU6050")
    print("Disponibles:", ", ".join(registro_mpu))
    print("Escriba dirección o nombre; 'salir' termina.")
    consultas = 0
    while consultas < MAX_CONSULTAS:
        numero = consultas + 1
        entrada = input(f"[{numero}/{MAX_CONSULTAS}] Registro: ").strip()
        if entrada.lower() == "salir":
            print("Consulta finalizada.")
            break
        consultas += 1
        if not entrada or len(entrada) > MAX_LONGITUD:
            print("Error: entrada vacía o muy larga.")
            continue
        clave = normalizar(entrada)
        if clave not in registro_mpu:
            clave = buscar_nombre(entrada)
        datos = registro_mpu.get(clave)
        if datos:
            mostrar(clave, datos)
            historial.append([entrada, clave, "OK"])
        else:
            print(f"Error controlado: '{entrada}' no existe "
                  "en el mapa del MPU6050.")
            historial.append([entrada, "-", "ERROR"])
    else:
        print(f"Límite de {MAX_CONSULTAS} consultas alcanzado: "
              "ciclo detenido.")
    print("Historial de consultas (lista):")
    for indice, (texto, clave, estado) in enumerate(historial, start=1):
        print(f" {indice}. {texto:<12} -> {clave:<4} {estado}")
    return historial


if __name__ == "__main__":
    consultar_registros()
