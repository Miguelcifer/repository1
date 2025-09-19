
from math import pi, sqrt

def circulo(radio):
    area = pi * radio ** 2
    perimetro = pi * radio * 2
    return area, perimetro

def rectangulo(base, altura):
    area = base * altura
    perimetro = 2 * (base + altura)
    return area, perimetro

def triangulo(base, altura):
    area = base * altura / 2
    perimetro = base + altura + sqrt(base ** 2 + altura ** 2) # Asumiendo que siempre es triángulo rectángulo
    return area, perimetro
