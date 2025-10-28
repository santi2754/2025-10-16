"""
Este es un programa que calcula el área de un rectángulo.
El usuario introduce la base y la altura del rectángulo,
y el programa devuelve el área.
Ejemplo de uso:
    Introduce la base del rectángulo: 5
    Introduce la altura del rectángulo: 10
    El área del rectángulo es: 50
"""
base= float(input("Introduce la base del rectángulo: "))
altura= float(input("Introduce la altura del rectángulo: "))   
 
def area_rectangulo(base, altura):
    return base * altura

area= area_rectangulo(base, altura)
print("El área del rectángulo es:", area)