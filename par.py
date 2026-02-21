def numero_par(numero, numero2):
    if (numero % 2 == 0 and numero2 % 2 == 0):
        return "Ambos números son pares"
    elif (numero % 2 != 0 and numero2 % 2 != 0):
        return "Ambos números son impares"
    elif (numero % 2 == 0 and numero2 % 2 != 0):
        return "El primer número es par y el segundo es impar"
    else: return "El primer número es impar y el segundo es par"