def pedir_numero ():
    correcto = True
    while (correcto):
        try:
            nume1 = int(input("Ingresa el primer número: "))
            nume2 = int(input("Ingresa el segundo número: "))
            correcto = False
            return nume1, nume2
        except ValueError:
            print("Error: Debes ingresar un número válido") 