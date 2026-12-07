class Aluno:
    def __init__(self, nome, idade, peso, mensalidade):
        self.__nome = ""
        self.__idade = 0
        self.__peso = 0.0
        self.__mensalidade = 0.0
        self.set_nome(nome)
        self.set_idade(idade)
        self.set_peso(peso)
        self.set_mensalidade(mensalidade)

    def get_nome(self): return self.__nome
    def get_idade(self): return self.__idade
    def get_peso(self): return self.__peso
    def get_mensalidade(self): return self.__mensalidade

    def set_nome(self,nome):
        if len(nome) >= 3 and len(nome) <= 80:
            self.__nome = nome
        else:
            print("Nome inválido(deve ter entre 3 e 80 caracteres")

    def set_idade(self, idade):
        if idade >= 14 and idade <= 80:
            self.__idade = idade
        else:
            print("Idade inválida(deve ser entre 14 e 80 anos)")

    def set_peso(self, peso):
        if peso >= 0:
            self.__peso = peso
        else:
            print("Peso inválido(deve ser maior que 0)")

    def set_mensalidade(self, mensalidade):
        if mensalidade >= 0:
            self.__mensalidade = mensalidade
        else:
            print("Mensalidade inválida(deve ser maior que 0)")

    def exibir_ficha(self):
        print(f"Nome: {self.get_nome()}")
        print(f"Idade: {self.get_idade()}")
        print(f"Peso: {self.get_peso()}")
        print(f"Mensalidade: {self.get_mensalidade()}")

    def aplicar_desconto(self, percentual):
        if percentual >= 0 and percentual <= 50 :
            desconto = self.__mensalidade * (percentual / 100)
            self.__mensalidade -= desconto
        else:
            print("Percentual inválido(deve ser maior que 0 e menor que 50)")
