#Paso 1 : Solicitar al usuario que ingrese el radio del circulo.
import math


radio = float(input("Por favor, ingrese el radio del círculo:"))#se utiliza float porque el radio puede venir en decimales

#Paso 2:  Calcular el área del círculo utilizando la fórmula area = π ¨* radio^2   

area = math.pi * (radio**2)
#Paso 3: Mostrar al usuario el área calculada
print(f"El área del círculo con radio {radio} es: {area}")
