import os

def limpiar_consola() -> None:
    if os.name == 'nt':
        os.system('cls')
    print("")

def esperar_menu() -> None:
    input("Toque enter para continuar...")
    limpiar_consola()

def mostrar_titulo(titulo):
    print(f"  {titulo} \n   -------------------------------------------------- ")

def mostrar_menu():
    print("     SISTEMA DE GESTIÓN DE ELECCIONES - UTN FRA")
    print("  --------------------------------------------------")
    print("   1.  Cargar votos")
    print("   2.  Mostrar votos")
    print("   3.  Partidos con menos del 10% De votos")
    print("   4.  Partidos con menos del 15% De votos")
    print("   5.  Partidos con menos del 20% De votos")
    print("   6.  Partidos con más de 500 votos")
    print("   7.  Partidos con más de 1000 votos")
    print("   8.  Partidos por encima del promedio")
    print("   9.  Partido(s) menos votado(s)")
    print("   10. Verificar segunda vuelta")
    print("   11. Hardcodear vector")
    print("   12. Ordenar partidos por nombre")
    print("   13.  Salir")
    print("  --------------------------------------------------")   

def mostrar_fila_partido(numero, votos_partido, porcentaje):
    print(f"  Partido {numero:>2} | Votos: {votos_partido:>6} | {porcentaje:.2f}%")

def mostrar_totales(total_votos, cantidad_partidos):
    print(f"  Partidos postulados : {cantidad_partidos}")
    print(f"  Total de votos      : {total_votos}")

def mostrar_sin_resultados():
    print(" No hay partidos con esas características.")

def mostrar_error_sin_datos():
    print("\n Primero debe cargar los votos (Opción 1).\n")

def mostrar_porcentaje_acumulado(porcentaje):
    print(f"  Porcentaje acumulado de la búsqueda : {porcentaje:.2f}%")

def mostrar_estadisticas_mas_votos(suma, cantidad, promedio):
    print(f"   Suma de votos : {suma}")
    print(f"   Cantidad      : {cantidad}")
    print(f"   Promedio      : {promedio:.2f}")

def mostrar_promedio_general(promedio):
    print(f"   Promedio general de votos : {promedio:.2f}")

def mostrar_segunda_vuelta_si():
    print("\n  Debe realizarse una segunda vuelta electoral.\n")

def mostrar_segunda_vuelta_no(numero, votos_partido, porcentaje):
    print("\n No debe realizarse una segunda vuelta electoral.")
    print("  PARTIDO GANADOR:")
    mostrar_fila_partido(numero, votos_partido, porcentaje)
    print()

def mostrar_nombre_partido(posicion, nombre):
    print(f"  {posicion}. {nombre}")
