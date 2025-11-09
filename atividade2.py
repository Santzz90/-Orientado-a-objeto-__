class Retangulo:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura
    def area(self):
        return (self.largura *self.altura)  
    def perimetro(self):
        return (2*(self.largura+self.altura))
retangulo = Retangulo(float(input("Digite a largura: ")),float(input("Digite a altura:")))
print("A área é ",retangulo.area())
print("O Perímetro é :",retangulo.perimetro())  