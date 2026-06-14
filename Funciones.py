from Inputs import ingresar_entero_positivo

CANTIDAD_PARTIDOS_INICIAL = 5 

def calcular_total(votos):
    total = 0
    for i in range(len(votos)):
        total = total + votos[i]
    return total

def calcular_promedio(votos):
    total = calcular_total(votos)
    return total / len(votos)

def calcular_porcentaje(votos_partido, total):
    if total == 0:
        return 0.0
    return (votos_partido / total) * 100

def obtener_minimo(votos):
    minimo = votos[0]
    for i in range(1, len(votos)):
        if votos[i] < minimo:
            minimo = votos[i]
    return minimo

def obtener_maximo(votos):
    maximo = votos[0]
    for i in range(1, len(votos)):
        if votos[i] > maximo:
            maximo = votos[i]
    return maximo

def calcular_suma_por_indices(votos, indices):
    suma = 0
    for i in range(len(indices)):
        suma = suma + votos[indices[i]]
    return suma

def calcular_promedio_por_indices(votos, indices):
   
    suma = calcular_suma_por_indices(votos, indices)
    return suma / len(indices)

def calcular_porcentaje_acumulado(votos, indices):
   
    total = calcular_total(votos)
    suma = calcular_suma_por_indices(votos, indices)
    return calcular_porcentaje(suma, total)

def cargar_votos():
   
    votos = []
    print(f"\n  Ingrese los votos para los {CANTIDAD_PARTIDOS_INICIAL} partidos:")
    for i in range(CANTIDAD_PARTIDOS_INICIAL):
        voto = ingresar_entero_positivo (f"    Partido {i + 1}: ")
        votos.append(voto)
    print(" Votos cargados exitosamente.\n")
    return votos

def buscar_menos_de_porcentaje(votos, limite):
   
    total = calcular_total(votos)
    resultado = []
    for i in range(len(votos)):
        porcentaje = calcular_porcentaje(votos[i], total)
        if porcentaje < limite:
            resultado.append(i)
    return resultado

def buscar_mas_de_votos(votos, limite):
    
    resultado = []
    for i in range(len(votos)):
        if votos[i] > limite:
            resultado.append(i)
    return resultado

def buscar_sobre_promedio(votos):
  
    promedio = calcular_promedio(votos)
    resultado = []
    for i in range(len(votos)):
        if votos[i] > promedio:
            resultado.append(i)
    return resultado

def buscar_menos_votado(votos):
   
    minimo = obtener_minimo(votos)
    resultado = []
    for i in range(len(votos)):
        if votos[i] == minimo:
            resultado.append(i)
    return resultado

def definir_segunda_vuelta(votos):
   
    total = calcular_total(votos)
    for i in range(len(votos)):
        porcentaje = calcular_porcentaje(votos[i], total)
        if porcentaje > 50:
            return False  
    return True           

def obtener_ganador(votos):
   
    total = calcular_total(votos)
    for i in range(len(votos)):
        porcentaje = calcular_porcentaje(votos[i], total)
        if porcentaje > 50:
            return i
    return -1

def hardcodear_votos():

    votos_partidos = [888, 555, 333, 1850, 999, 777, 1400, 180, 2500, 60]
    return votos_partidos

def ordenar_lista(lista):
    
    lista_ordenada = lista.copy()
    n = len(lista_ordenada)

    for izq in range(n - 1):                  
        for der in range(n - 1 - izq):            
            if lista_ordenada[izq] > lista_ordenada[der]:
                aux = lista_ordenada[izq]
                lista_ordenada[izq] = lista_ordenada[der]
                lista_ordenada[der] = aux

    return lista_ordenada
