def calculadora ():
   """ sumar
    restar
    dividir 
    multiplicar

    return resultado
    print("esto no se ejecutara")"""
   
from sumar import sumar
from restar import restar
from multiplicar import multiplicar   
from dividir import dividir
from par import numero_par
from pedir import pedir_numero

continuar = True
while (continuar):
    print("bienvenido a la claculadora, selecciona la operación que deseas realizar: ")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

    
    opcion = int(input("¿Que operación deseas realizar? Ingreesa el número correspondiente: "))

    if (opcion >=1 and opcion <= 4):  
        numero, numero2 = pedir_numero()

    match opcion:
        case 1: print(f"Resultado de la suma es: {sumar(numero, numero2)}") 
        case 2: print(f"Resultado de la resta es: {restar(numero, numero2)}")
        case 3: print(f"Resultado de la multiplicación es: {multiplicar(numero, numero2)}")
        case 4: print(f"Resultado de la división es: {dividir(numero, numero2)}")
        case 5: 
            continuar = False 
            print("Gracias por usar la calculadora, hasta luego!")
        case _: print("Selecciona una opción correcta")