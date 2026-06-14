from Inputs import *

from Funciones import *

from Prints import *


# Opción 2: Mostrar votos

def opcion_mostrar_votos(votos):
    mostrar_titulo("LISTADO DE PARTIDOS POLÍTICOS")
    total = calcular_total(votos)
    for i in range(len(votos)):
        porcentaje = calcular_porcentaje(votos[i], total)
        mostrar_fila_partido(i + 1, votos[i], porcentaje)
    mostrar_totales(total, len(votos))

# Opciones 3-5: Partidos con menos de X% 

def opcion_partidos_menos_porcentaje(votos, limite):
    
    mostrar_titulo(f"PARTIDOS CON MENOS DEL {limite}% DE VOTOS")
    indices = buscar_menos_de_porcentaje(votos, limite)

    if len(indices) == 0:
        mostrar_sin_resultados()
        return

    total = calcular_total(votos)
    for i in range(len(indices)):
        ind = indices[i]
        porcentaje = calcular_porcentaje(votos[ind], total)
        mostrar_fila_partido(ind + 1, votos[ind], porcentaje)

    poj_acumulado = calcular_porcentaje_acumulado(votos, indices)
    mostrar_porcentaje_acumulado(poj_acumulado)

# Opciones 6-7: Partidos con más de cantidad de x votos 

def opcion_partidos_mas_votos(votos, limite):
    
    mostrar_titulo(f"PARTIDOS CON MÁS DE {limite} VOTOS")
    indices = buscar_mas_de_votos(votos, limite)

    if len(indices) == 0:
        mostrar_sin_resultados()
        return

    total = calcular_total(votos)
    for i in range(len(indices)):
        ind = indices[i]
        porcentaje = calcular_porcentaje(votos[ind], total)
        mostrar_fila_partido(ind + 1, votos[ind], porcentaje)

    suma     = calcular_suma_por_indices(votos, indices)
    cantidad = len(indices)
    promedio = calcular_promedio_por_indices(votos, indices)
    mostrar_estadisticas_mas_votos(suma, cantidad, promedio)

# Opción 8: Partidos por encima del promedio

def opcion_partidos_sobre_promedio(votos):
    
    mostrar_titulo("PARTIDOS POR ENCIMA DEL PROMEDIO")
    promedio_general = calcular_promedio(votos)
    mostrar_promedio_general(promedio_general)
   
    indices = buscar_sobre_promedio(votos)

    if len(indices) == 0:
        mostrar_sin_resultados()
        return

    total = calcular_total(votos)
    for i in range(len(indices)):
        ind = indices[i]
        porcentaje = calcular_porcentaje(votos[ind], total)
        mostrar_fila_partido(ind + 1, votos[ind], porcentaje)

    pct_acumulado = calcular_porcentaje_acumulado(votos, indices)
    mostrar_porcentaje_acumulado(pct_acumulado)

# Opción 9: Partido menos votado

def opcion_partido_menos_votado(votos):
    
    mostrar_titulo("PARTIDO(S) MENOS VOTADO(S)")
    indices = buscar_menos_votado(votos)
    total = calcular_total(votos)
    for i in range(len(indices)):
        ind = indices[i]
        porcentaje = calcular_porcentaje(votos[ind], total)
        mostrar_fila_partido(ind + 1, votos[ind], porcentaje)

# Opción 10: Verificar segunda vuelta

def opcion_segunda_vuelta(votos):
   
    mostrar_titulo("VERIFICACIÓN DE SEGUNDA VUELTA")
    if definir_segunda_vuelta (votos):
        mostrar_segunda_vuelta_si()
    else:
        ind_ganador = obtener_ganador(votos)
        total = calcular_total(votos)
        porcentaje = calcular_porcentaje(votos[ind_ganador], total)
        mostrar_segunda_vuelta_no(ind_ganador + 1, votos[ind_ganador], porcentaje)

# Opción 11: Hardcodear vector

def opcion_hardcodear():
   
    nuevo_vector = hardcodear_votos()
    print("\n Vector reemplazado. Ahora hay 10 partidos hardcodeados.\n")
    return nuevo_vector

# Opción 12: Ordenar partidos por nombre 

def opcion_ordenar_nombres():
   
    lista_nombres = [
        "Frente UTN",
        "Alianza Scarafilo",
        "La libertad de Baus",
        "Unidad de Python",
        "Frente de Java",
    ]
    mostrar_titulo("PARTIDOS ORDENADOS ALFABÉTICAMENTE (A-Z)")
    lista_ordenada = ordenar_lista(lista_nombres)
    for i in range(len(lista_ordenada)):
        mostrar_nombre_partido(i + 1, lista_ordenada[i])

# Menu principal

def ejecutar_menu():
   
    votos = []
    datos_cargados = False

    while True:
        limpiar_consola() 
        mostrar_menu()
        opcion = ingresar_opcion_menu("\n  >> Opción: ", 1, 13)

        if opcion == 13:
            limpiar_consola() 
            print("\n  ¡Hasta luego!\n")
            break

        elif opcion == 1:
            limpiar_consola() 
            votos = cargar_votos()
            datos_cargados = True

        elif opcion == 11:
            limpiar_consola() 
            votos = opcion_hardcodear()
            datos_cargados = True

        elif opcion == 12:
            limpiar_consola() 
            opcion_ordenar_nombres()

        elif not datos_cargados:
            mostrar_error_sin_datos()

        elif opcion == 2:
            limpiar_consola() 
            opcion_mostrar_votos(votos)

        elif opcion == 3:
            limpiar_consola() 
            opcion_partidos_menos_porcentaje(votos, 10)

        elif opcion == 4:
            limpiar_consola() 
            opcion_partidos_menos_porcentaje(votos, 15)

        elif opcion == 5:
            limpiar_consola() 
            opcion_partidos_menos_porcentaje(votos, 20)

        elif opcion == 6:
            limpiar_consola() 
            opcion_partidos_mas_votos(votos, 500)

        elif opcion == 7:
            limpiar_consola() 
            opcion_partidos_mas_votos(votos, 1000)

        elif opcion == 8:
            limpiar_consola() 
            opcion_partidos_sobre_promedio(votos)

        elif opcion == 9:
            limpiar_consola() 
            opcion_partido_menos_votado(votos)

        elif opcion == 10:
            limpiar_consola() 
            opcion_segunda_vuelta(votos)
        if opcion != 13:
            esperar_menu()
