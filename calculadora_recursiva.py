def suma_digitos_recursiva(n):
    """
    Calcula la suma de los dígitos de un número entero positivo 'n' de forma recursiva.
    """
    
    if n == 0:
        return 0
    
    ultimo_digito = n % 10
    
   
    numero_restante = n // 10
    
    # La suma total es el último dígito más la suma recursiva del resto del número.
    return ultimo_digito + suma_digitos_recursiva(numero_restante)


numero1 = 456
resultado1 = suma_digitos_recursiva(numero1)
print(f"La suma de los dígitos de {numero1} es: {resultado1}") 


numero2 = 91
resultado2 = suma_digitos_recursiva(numero2)
print(f"La suma de los dígitos de {numero2} es: {resultado2}") 


numero3 = 1005
resultado3 = suma_digitos_recursiva(numero3)
print(f"La suma de los dígitos de {numero3} es: {resultado3}")
