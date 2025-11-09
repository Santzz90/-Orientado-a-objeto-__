class funcionario: 
    def __init__(self,nome, salario):
         self.nome = nome 
         self.salario= salario 
    def dados(self): 
         print (f"nome:{self.nome}")
         print (f"salario: {self.salario:,.2f}")
    #criando o gerente que herda de funcionario
class gerente(funcionario): 
     def __init__(self,nome,salario,departamento):
        super().__init__ (nome, salario)
        self.departamento = departamento
     def dados (self):
        super().dados()
        print (f"departamento {self.departamento}")
funcionario1 = funcionario("Jacarezin da penha", 20000.00)
funcionariofoda = gerente("Mario", 40000.00, "Administração")
funcionariofoda.dados()
    
    
           

   

