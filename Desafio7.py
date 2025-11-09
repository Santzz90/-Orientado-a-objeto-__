class produto :
    def __init__(self,nome, preco,quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade
    def vendas (self, qtd_vendas):
        if qtd_vendas <= self.quantidade:
            print (f" venda de {qtd_vendas} unidades de {self.nome} vendidas")
            return True
        else: 
            print (f" venda não realizada. estoque insuficiente de {self.nome}")
            return False
    def repor(self, qtd_resposta):
        self.quantidade += qtd_resposta
        print (f"reposicao de {qtd_resposta} unidade de {self.nome}")
    def estoque (self):
        print (f"{self.nome}")
        print (f"preço und {self.preco:,.2f}")
        print (f"quantidade em estoque: {self.quantidade}")

picanha = produto ("picanha", 69.99, 100)
picanha.estoque()
picanha.vendas(30)
picanha.estoque()
picanha.repor(50)
picanha.estoque()
        
    

        

        