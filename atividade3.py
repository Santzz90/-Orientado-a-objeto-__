class Carro:
    def __init__(self, modelo, velocidade): 
        self.modelo = modelo 
        self.velocidade = max(0, velocidade) 
    def acelerar(self, valor):
        if valor > 0:
            self.velocidade += valor
        else:
            print("a aceleração deve ser maior que zero") 
    def frear (self, valor):
        if valor > 0 :
            self.velocidade = max (0,self.velocidade - valor)
        else: 
            print ("a frenagem deve ser maior que zero")
    def mostrar_velocidade(self):
        return self.velocidade
    def __str__(self):
        return f"Carro {self.modelo} - Velocidade atual: {self.velocidade} km/h"
meu_carro = Carro  ("Civic", 20)
print("Estado inicial:", meu_carro)
print("Aceleração ")
meu_carro.acelerar(40)
print(f"Velocidade após acelerar 40: {meu_carro.mostrar_velocidade()} km/h")
print("Frenagem")
meu_carro.frear(50)
print(f"Velocidade após frear 50: {meu_carro.mostrar_velocidade()} km/h")