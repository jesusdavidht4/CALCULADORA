def sumar (a,b):
    return a + b

def restar (a,b):
    return a - b

def multiplicar (a,b):
    return a * b

def dividir (a,b):
    return a / b

def validarnumero ():
    try
        primernumero : int(input("Ingresa un numero:"))
    except ValueError:
        print("Error: Entrada inválida, no es un número entero.")