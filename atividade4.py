class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.saldo = max(0, saldo_inicial)
    def depositar(self, valor): #depositando o valor na conta
        if valor > 0:
            self.saldo += valor 
            print(f"depósito de R${valor:.2f} realizado") # duas casas decimais
        else:
            print("erro: O valor do depósito deve ser positivo.")
    def sacar(self, valor):
        if valor <= 0:
            print("erro: você está sem din din")
            return False
        if valor <= self.saldo:
            self.saldo -= valor
            print(f"Saque de R${valor:.2f} realizado com sucesso.")
            return True
        else:
            print(f"Erro: Saldo insuficiente. Saldo atual: R${self.saldo:.2f}") #mesma coisa
            return False
    def exibir_saldo(self):
        return f"Titular: {self.titular} Saldo atual: R${self.saldo:.2f}"

conta_joao = ContaBancaria ("João Silva", 1000.00)
print(conta_joao.exibir_saldo())
print("teste de depósito")
conta_joao.depositar(250.50)
print(conta_joao.exibir_saldo())

print("teste de saque")
conta_joao.sacar(500.00)
print(conta_joao.exibir_saldo())

print("saldo insuficiente")
conta_joao.sacar(1500.00) 
print(conta_joao.exibir_saldo())