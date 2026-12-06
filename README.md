# 202037696_Grupo09 – Sistema integrado de supervisión industrial

Proyecto de la Tarea 5 del curso **Lenguajes Interpretados (202037696)**, UNAD – ECBTI.
Autor: José Eugenio Holguín Díaz (desarrollo individual por la Regla de Contingencia de Roles).
Tutor: Luis Fernando Salas Núñez.

## Estructura

| Archivo | Origen | Descripción |
|---|---|---|
| `modulo1_sobrecorriente.py` | Tarea 4 | Detección de sobrecorriente en una subestación. Búsqueda O(1) con `frozenset`. |
| `modulo2_control_autoclave.py` | Tarea 2 | Lazo de control de temperatura de un autoclave de alimentos (sensor MAX31855). |
| `modulo3_registros_mpu6050.py` | Tarea 3 | Diccionario anidado de registros del MPU6050 y consulta segura con `.get()`. |
| `main.py` | Tarea 5 | Integra los tres módulos en un solo programa. |

## Ejecución

```bash
python main.py
```

En Google Colab:

```python
!git clone https://github.com/arcnine26-jpg/202037696_Grupo09.git
%cd 202037696_Grupo09
!python main.py
```

## Estándar de estilo

Todo el código sigue PEP 8: indentación de 4 espacios, nombres en `snake_case`,
constantes en MAYÚSCULAS, líneas de 79 caracteres como máximo y docstrings según PEP 257.

## Rendimiento (módulo 1)

| Versión | Tiempo por consulta (`%%timeit -n 100 -r 7`) |
|---|---|
| Original (búsqueda lineal O(N)) | 849 µs ± 35.9 µs |
| Optimizada (`frozenset`, O(1)) | 147 ns ± 17.7 ns |

Reducción del 99.98 % (unas 5 776 veces más rápido).
