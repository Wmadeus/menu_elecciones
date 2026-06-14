def es_entero_valido(cadena):
    if len(cadena) == 0:
        return False

    inicio = 0
    if cadena[0] == '-':
        if len(cadena) == 1: 
            return False
        inicio = 1

    for i in range(inicio, len(cadena)):
        codigo = ord(cadena[i])
        if codigo < 48 or codigo > 57:  
            return False

    return True

def ingresar_entero_positivo(mensaje):
    while True:
        entrada = input(mensaje)
        if es_entero_valido(entrada):
            numero = int(entrada)
            if numero > 0:
                return numero
            else:
                print(" NO SE PERMITEN CEROS NI NUMEROS NEGATIVOS \n Reingrese nuevamente.")
        else:
            print("  DATO INVÁLIDO \n Ingrese un número entero positivo.")

def ingresar_opcion_menu(mensaje, minimo, maximo):
    while True:
        entrada = input(mensaje)
        if es_entero_valido(entrada):
            opcion = int(entrada)
            if minimo <= opcion <= maximo:
                return opcion
            else:
                print(f" Ingrese una opción entre {minimo} y {maximo}")
        else:
            print("  OPCION INVÁLIDA \n Debe ingresar un número")