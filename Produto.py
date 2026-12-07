class Produto:
    def __init__(self, nome, preco, estoque):
        self.__nome = ""
        self.__preco = 0.0
        self.__estoque = 0
        self.set_nome(nome)
        self.set_preco(preco)
        self.set_estoque(estoque)

    def get_nome(self): return self.__nome
    def get_preco(self): return self.__preco
    def get_estoque(self): return self.__estoque

    def set_nome(self,nome):
        if len(nome) >= 2 and len(nome) <= 100:
            self.__nome = nome
        else:
            print("Nome fora do escopo, operação inválida")

    def set_preco(self, valor):
        if valor >= 0:
            self.__preco = valor
        else:
            print(" Preço não pode ser negativo.")

    def set_estoque(self, qtd):
        if qtd >= 0:
            self.__estoque = qtd
        else:
            print(" Estoque não pode ser negativo.")

    def exibir(self):
        print(f"Produto: {self.get_nome()}")
        print(f"Preço:   R$ {self.get_preco():.2f}")
        print(f"Estoque: {self.get_estoque()} unidades")

p = Produto("Teclado", -150.0, -5)  # Valores inválidos bloqueados
p.exibir()   # Exibe os valores padrão (0.0 e 0)

from datetime import date

class ProdutoPerecivel(Produto):
    def __init__(self, nome, preco, estoque , data_validade):
        super().__init__(nome, preco, estoque)
        self.__validade = data_validade

    def get_data_validade(self):
        return self.__validade

    def set_data_validade(self, data):
        if isinstance(data, date):
            self.__validade = data
        else:
            print("data_validade deve ser um objeto date(aaaa,mm,dd)")

    def esta_vencido(self):
        return date.today() > self.__validade

    def exibir(self):
        super().exibir()
        print(f"Validade: {self.__validade}")
        status = "VENCIDO" if self.esta_vencido() else "No prazo"
        print(f"Status:   {status}")

pp1 = ProdutoPerecivel("Macarrão", 55, 10, date(2026, 10, 20))
pp1.exibir()