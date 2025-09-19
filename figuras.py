import math
def rectangulo(base, altura):
	area= base*altura
	perimetro=2*(base+altura)
	return area, perimetro

def triangulo(base, altura):
    area=(base*altura)/2
    perimetro=(base+altura)+ math.sqrt(base**2+altura**2)
    return area, perimetro

def circulo(base,altura):
    area=(base/2)**2*math.pi
    perimetro=math.pi*base
    return area, perimetro