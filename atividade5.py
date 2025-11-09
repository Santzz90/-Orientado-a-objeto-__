class aluno:
    def __init__(self,nome, nota1, nota2):
        self.nome = nome
        self.nota1 = nota1
        self.nota2 = nota2
    def media (self): 
        return (self.nota1 + self.nota2) / 2
    def aprovado (self):
        return self.media () >= 7
aluno_1 = aluno("Boneco1234", 9.0, 7.0)   
print(f"o nome do aluno é: {aluno_1.nome}")
print (f" A media do aluno é: {aluno_1.media()}")
if aluno_1.aprovado():
    print("Aluno aprovado")
else: 
    print ("Aluno reprovado")