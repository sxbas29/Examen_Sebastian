import math

class Areas:
    def __init__ (self):
        self.base=0
        self.altura=0
        self.radio=0

    def Triangulo(self):
        self.base=float(input("Dame la base del triangulo: "))
        self.altura=float(input("Dame la altura del triangulo: "))
        area_triangulo=self.base*self.altura/2
        print(f"El area del triangulo es: {area_triangulo}")

    def Rectangulo(self):
        self.base=float(input("Dame la base del rectangulo: "))
        self.altura=float(input("Dame la altura del rectangulo: "))
        area_rectangulo=self.base*self.altura
        print(f"El area del rectangulo es: {area_rectangulo}")

    def Circulo(self):
        self.radio=float(input("Dame el radio del circulo: "))
        area_circulo=(math.pi*self.radio)**2
        print(f"El area del circulo es {area_circulo}")

    
