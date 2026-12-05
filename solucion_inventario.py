#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===============================================================================
 UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
 Curso      : Fundamentos de Programación (Código 213022)
 Grupo      : 213022_788
 Programa   : Ingeniería de IA y ciencia de datos
 Estudiante : Emanuel Velásquez Varón
 Actividad  : Fase 5 - Evaluación Final POA
 Problema   : 3 - Inventario
-------------------------------------------------------------------------------
 Descripción:
   Programa que administra el inventario de una pequeña empresa de
   tecnología y oficina. Los artículos se guardan en una matriz
   bidimensional con el formato:

        [Código, Nombre, Stock Actual, Stock Mínimo]

   Para cada artículo se calcula la cantidad que se debe pedir:
     - Si Stock Actual < Stock Mínimo  -> Cantidad = Stock Mínimo - Stock Actual
     - En caso contrario               -> Cantidad = 0

   El programa muestra un reporte en forma de tabla ASCII, un resumen
   estadístico (total de unidades a pedir y artículo con mayor déficit)
   y un menú interactivo para consultar artículos por código.
===============================================================================
"""

# Importamos tipos para documentar qué recibe y qué devuelve cada función.
from typing import Dict, List, Optional, Union

# -----------------------------------------------------------------------------
# ALIAS DE TIPOS (hacen el código más legible)
# -----------------------------------------------------------------------------
Fila = List[Union[str, int]]  # Una fila: [código, nombre, stock actual, stock mínimo]
Matriz = List[Fila]           # La matriz: una lista de filas
Estadisticas = Dict[str, Union[int, Optional[Fila]]]  # Resumen del inventario

# -----------------------------------------------------------------------------
# CONSTANTES: posición de cada columna dentro de una fila de la matriz
# -----------------------------------------------------------------------------
COL_CODIGO = 0        # Columna 0: código del artículo
COL_NOMBRE = 1        # Columna 1: nombre del artículo
COL_STOCK_ACTUAL = 2  # Columna 2: unidades disponibles hoy
COL_STOCK_MINIMO = 3  # Columna 3: unidades mínimas que deben existir

# Ancho (en caracteres) de cada columna de la tabla que se imprime.
ANCHOS: List[int] = [9, 22, 12, 12, 10, 13]

# Encabezados de la tabla del reporte.
ENCABEZADOS: List[str] = ["CÓDIGO", "NOMBRE", "STOCK ACT.",
                          "STOCK MÍN.", "A PEDIR", "ESTADO"]

# -----------------------------------------------------------------------------
# MATRIZ BIDIMENSIONAL DE INVENTARIO (5 artículos de tecnología y oficina)
# Formato de cada fila: [Código, Nombre, Stock Actual, Stock Mínimo]
# -----------------------------------------------------------------------------
INVENTARIO: Matriz = [
    ["TEC-001", "Mouse inalámbrico", 8, 15],     # Faltan 7 unidades
    ["TEC-002", "Teclado USB", 20, 10],          # Stock suficiente
    ["OFI-003", "Resma papel carta", 5, 25],     # Faltan 20 unidades
    ["TEC-004", "Memoria USB 32 GB", 12, 12],    # Justo en el mínimo
    ["OFI-005", "Cuaderno argollado", 3, 20],    # Faltan 17 unidades
]


# =============================================================================
# FUNCIONES DE LÓGICA DE NEGOCIO
# =============================================================================
def calcular_cantidad_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula cuántas unidades se deben pedir de un artículo (función pura).

    Regla de negocio:
        Si stock_actual < stock_minimo -> stock_minimo - stock_actual
        De lo contrario                -> 0

    Args:
        stock_actual: Unidades disponibles actualmente.
        stock_minimo: Unidades mínimas que deben existir.

    Returns:
        int: Cantidad de unidades a pedir (nunca negativa).
    """
    if stock_actual < stock_minimo:          # Condicional: ¿hay déficit?
        return stock_minimo - stock_actual   # Sí: se pide la diferencia
    else:
        return 0                             # No: no se pide nada


def determinar_estado(cantidad_pedir: int) -> str:
    """
    Devuelve un texto que describe el estado del artículo.

    Args:
        cantidad_pedir: Unidades a pedir calculadas para el artículo.

    Returns:
        str: "PEDIR" si hay que reabastecer, "OK" si el stock es suficiente.
    """
    if cantidad_pedir > 0:   # Si hay algo por pedir...
        return "PEDIR"       # ...el artículo necesita reabastecimiento
    else:
        return "OK"          # ...en caso contrario está bien abastecido


# =============================================================================
# FUNCIONES DE PRESENTACIÓN (salida en consola)
# =============================================================================
def construir_separador(anchos: List[int]) -> str:
    """
    Construye una línea separadora del tipo +-----+-----+ para la tabla.

    Args:
        anchos: Lista con el ancho de cada columna.

    Returns:
        str: Línea separadora lista para imprimir.
    """
    partes: List[str] = []                 # Aquí guardamos cada tramo de guiones
    for ancho in anchos:                   # Ciclo: un tramo por columna
        partes.append("-" * (ancho + 2))   # +2 por el espacio a cada lado
    return "+" + "+".join(partes) + "+"    # Unimos los tramos con '+'


def construir_fila(valores: List[str], anchos: List[int]) -> str:
    """
    Construye una fila de la tabla con cada valor ajustado a su columna.

    Args:
        valores: Textos que van en cada celda.
        anchos: Ancho de cada columna.

    Returns:
        str: Fila formateada del tipo | v1 | v2 | ... |
    """
    celdas: List[str] = []                       # Celdas ya formateadas
    for indice in range(len(valores)):           # Ciclo por cada columna
        texto = str(valores[indice])             # Convertimos el valor a texto
        ancho = anchos[indice]                   # Ancho de esta columna
        if len(texto) > ancho:                   # Si el texto no cabe...
            texto = texto[: ancho - 1] + "."     # ...lo recortamos con un punto
        if indice >= 2 and indice <= 4:          # Columnas numéricas...
            celdas.append(texto.rjust(ancho))    # ...alineadas a la derecha
        else:
            celdas.append(texto.ljust(ancho))    # Texto alineado a la izquierda
    return "| " + " | ".join(celdas) + " |"      # Unimos con el borde '|'


def imprimir_titulo(titulo: str) -> None:
    """
    Procedimiento que imprime un título centrado y enmarcado.

    Args:
        titulo: Texto del título.
    """
    ancho_total = sum(ANCHOS) + 3 * len(ANCHOS) + 1   # Mismo ancho que la tabla
    print("=" * ancho_total)                          # Línea superior
    print(titulo.center(ancho_total))                 # Título centrado
    print("=" * ancho_total)                          # Línea inferior


def generar_informe_inventario(matriz: Matriz) -> List[int]:
    """
    Recorre la matriz, calcula la cantidad a pedir de cada artículo e
    imprime el reporte completo como tabla ASCII.

    Args:
        matriz: Matriz de inventario [Código, Nombre, Stock Actual, Stock Mínimo].

    Returns:
        List[int]: Cantidades a pedir, en el mismo orden de la matriz.
    """
    separador = construir_separador(ANCHOS)           # Línea +----+----+
    cantidades: List[int] = []                        # Resultado por artículo

    imprimir_titulo("REPORTE DE INVENTARIO - CANTIDADES A PEDIR")
    print(separador)
    print(construir_fila(ENCABEZADOS, ANCHOS))        # Fila de encabezados
    print(separador)

    for fila in matriz:                               # Ciclo: recorre cada artículo
        codigo = str(fila[COL_CODIGO])                # Lee el código
        nombre = str(fila[COL_NOMBRE])                # Lee el nombre
        stock_actual = int(fila[COL_STOCK_ACTUAL])    # Lee el stock actual
        stock_minimo = int(fila[COL_STOCK_MINIMO])    # Lee el stock mínimo

        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)  # Regla de negocio
        estado = determinar_estado(cantidad)          # "PEDIR" u "OK"
        cantidades.append(cantidad)                   # Guarda el resultado

        valores = [codigo, nombre, str(stock_actual), str(stock_minimo),
                   str(cantidad), estado]             # Datos de la fila a imprimir
        print(construir_fila(valores, ANCHOS))        # Imprime la fila

    print(separador)                                  # Cierra la tabla
    return cantidades                                 # Devuelve los cálculos


# =============================================================================
# FUNCIONES DE ANÁLISIS
# =============================================================================
def obtener_estadisticas_inventario(matriz: Matriz) -> Estadisticas:
    """
    Calcula un resumen estadístico del inventario.

    Args:
        matriz: Matriz de inventario.

    Returns:
        dict con las claves:
            "total_articulos"   -> número de artículos registrados
            "articulos_a_pedir" -> cuántos artículos necesitan pedido
            "total_unidades"    -> suma de unidades a pedir
            "mayor_deficit"     -> fila del artículo con mayor déficit (o None)
            "valor_deficit"     -> unidades del mayor déficit
    """
    total_unidades = 0                   # Acumulador de unidades a pedir
    articulos_a_pedir = 0                # Contador de artículos con déficit
    mayor_deficit: Optional[Fila] = None # Artículo con mayor déficit
    valor_deficit = 0                    # Valor del mayor déficit encontrado

    for fila in matriz:                  # Ciclo: recorre todos los artículos
        cantidad = calcular_cantidad_pedir(int(fila[COL_STOCK_ACTUAL]),
                                           int(fila[COL_STOCK_MINIMO]))
        total_unidades += cantidad       # Acumula las unidades
        if cantidad > 0:                 # ¿El artículo necesita pedido?
            articulos_a_pedir += 1       # Sí: se cuenta
        if cantidad > valor_deficit:     # ¿Supera el mayor déficit hasta ahora?
            valor_deficit = cantidad     # Actualiza el máximo
            mayor_deficit = fila         # Guarda el artículo

    return {
        "total_articulos": len(matriz),
        "articulos_a_pedir": articulos_a_pedir,
        "total_unidades": total_unidades,
        "mayor_deficit": mayor_deficit,
        "valor_deficit": valor_deficit,
    }


def mostrar_estadisticas(estadisticas: Estadisticas) -> None:
    """
    Procedimiento que imprime el resumen estadístico en consola.

    Args:
        estadisticas: Diccionario devuelto por obtener_estadisticas_inventario().
    """
    imprimir_titulo("RESUMEN ESTADÍSTICO DEL INVENTARIO")
    print(f"  Artículos registrados          : {estadisticas['total_articulos']}")
    print(f"  Artículos que requieren pedido : {estadisticas['articulos_a_pedir']}")
    print(f"  Total de unidades a pedir      : {estadisticas['total_unidades']}")

    fila = estadisticas["mayor_deficit"]            # Artículo con mayor déficit
    if fila is not None:                            # ¿Existe alguno con déficit?
        print(f"  Artículo con mayor déficit     : {fila[COL_CODIGO]} - "
              f"{fila[COL_NOMBRE]} ({estadisticas['valor_deficit']} unidades)")
    else:
        print("  Artículo con mayor déficit     : Ninguno (inventario completo)")
    print()


def buscar_articulo(matriz: Matriz, codigo: str) -> Optional[Fila]:
    """
    Busca un artículo por su código usando un ciclo while.

    Args:
        matriz: Matriz de inventario.
        codigo: Código a buscar (no distingue mayúsculas/minúsculas).

    Returns:
        La fila encontrada o None si el código no existe.
    """
    indice = 0                                           # Empezamos en la fila 0
    while indice < len(matriz):                          # Ciclo mientras queden filas
        if str(matriz[indice][COL_CODIGO]).upper() == codigo.strip().upper():
            return matriz[indice]                        # Encontrado: se devuelve
        indice += 1                                      # Siguiente fila
    return None                                          # No se encontró


def consultar_articulo(matriz: Matriz) -> None:
    """
    Procedimiento que pide un código al usuario y muestra el detalle del artículo.

    Args:
        matriz: Matriz de inventario.
    """
    codigo = input("  Ingrese el código del artículo (ej. TEC-001): ")
    fila = buscar_articulo(matriz, codigo)               # Búsqueda con while
    if fila is None:                                     # ¿No existe?
        print(f"  [!] No existe un artículo con el código '{codigo.strip()}'.\n")
    else:
        cantidad = calcular_cantidad_pedir(int(fila[COL_STOCK_ACTUAL]),
                                           int(fila[COL_STOCK_MINIMO]))
        print(f"  Código       : {fila[COL_CODIGO]}")
        print(f"  Nombre       : {fila[COL_NOMBRE]}")
        print(f"  Stock actual : {fila[COL_STOCK_ACTUAL]}")
        print(f"  Stock mínimo : {fila[COL_STOCK_MINIMO]}")
        print(f"  A pedir      : {cantidad} ({determinar_estado(cantidad)})\n")


def mostrar_menu() -> str:
    """
    Muestra el menú principal y devuelve la opción digitada.

    Returns:
        str: Opción elegida por el usuario.
    """
    print("------------------- MENÚ PRINCIPAL -------------------")
    print("  1. Ver reporte de inventario")
    print("  2. Ver resumen estadístico")
    print("  3. Consultar un artículo por código")
    print("  4. Salir")
    return input("  Seleccione una opción (1-4): ").strip()


# =============================================================================
# PROGRAMA PRINCIPAL
# =============================================================================
def main() -> None:
    """Procedimiento principal: muestra el reporte, las estadísticas y el menú."""
    generar_informe_inventario(INVENTARIO)                      # Reporte inicial
    print()
    mostrar_estadisticas(obtener_estadisticas_inventario(INVENTARIO))

    opcion = ""                                                 # Opción del menú
    while opcion != "4":                                        # Ciclo del menú
        try:
            opcion = mostrar_menu()                             # Lee la opción
        except (EOFError, KeyboardInterrupt):                   # Cierre abrupto
            opcion = "4"                                        # Se trata como salir
            print()

        if opcion == "1":
            print()
            generar_informe_inventario(INVENTARIO)
            print()
        elif opcion == "2":
            print()
            mostrar_estadisticas(obtener_estadisticas_inventario(INVENTARIO))
        elif opcion == "3":
            print()
            try:
                consultar_articulo(INVENTARIO)
            except (EOFError, KeyboardInterrupt):
                opcion = "4"
                print()
        elif opcion == "4":
            print("\n  Programa finalizado. ¡Gracias por usar el sistema de inventario!")
        else:
            print("  [!] Opción no válida. Digite un número del 1 al 4.\n")


# Punto de entrada: main() solo se ejecuta si el archivo se corre directamente.
if __name__ == "__main__":
    main()
