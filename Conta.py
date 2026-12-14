class conta:
    def __init__(self, titular, saldo):
        self.__titular = ""
        self.__saldo = 0.0
        self.set_titular(titular)
        self.set_saldo(saldo)

    def get_titular(self): return self.__titular
    def get_saldo(self): return self.__saldo    

    def set_titular(self, titular):
        if len(titular) > 0:
            self.__titular = titular
        else:
            print("Nome inválido")

    def set_saldo(self, saldo):
        if saldo >= 0:
            self.__saldo = saldo
        else:
            print("Saldo inválido(deve ser >= 0)")

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
        else:
            print("Valor inválido(deve ser maior que 0)")

    def extrato(self):
        print("===### Extrato ###===")
        print(f"Titular: {self.get_titular()}")
        print(f"Saldo: {self.get_saldo():.2f}")

class ContaCorrente(conta):
    def __init__(self, titular, saldo, limite):
        self.__limite = 0.0
        self.set_limite(limite)        
        super().__init__(titular, saldo)
    

    def get_limite(self): return self.__limite

    def set_limite(self, limite):
        if limite >= 0:
            self.__limite = limite
        else:
            print("Limite inválido(deve ser >= 0)")

    def set_novo_saldo(self, saldo):
        if saldo >= -self.__limite:
            self._conta__saldo = saldo
        else:
            print("Saldo inválido(deve ser >= 0)")

    def sacar(self, valor):
        if (self.get_saldo() + self.get_limite()) >= valor:
            self.set_novo_saldo(self.get_saldo() - valor)
        else:
            print("Valor inválido(A conta não pode ultrapassar o total + limite)")

    def extrato(self):
        super().extrato()
        print(f"Limite: {self.get_limite():.2f}")

class ContaPoupanca(conta):
    def __init__(self, titular, saldo, taxa_rendimento):
        super().__init__(titular, saldo)
        self.__taxa_rendimento = 0.0
        self.set_taxa_rendimento(taxa_rendimento)

    def get_taxa_rendimento(self): return self.__taxa_rendimento

    def set_taxa_rendimento(self, taxa):
        if taxa >= 0.1 and taxa <= 5:
            self.__taxa_rendimento = taxa
        else:
            print("Valor inválido(deve estar entre 0.1 e 5.0)") 

    def render(self):
        self.set_saldo(self.get_saldo() + (self.get_saldo() * (self.get_taxa_rendimento() / 100)))

    def extrato(self):
        super().extrato()
        print(f"Taxa de rendimento: {self.get_taxa_rendimento():.2f}%")    

cc = ContaCorrente("Pedro", 500, 500)
cc.depositar(100)
cc.sacar(800)
cc.sacar(500)
cc.extrato()

cp = ContaPoupanca("Marta", 1000, 1.5)
cp.render()
cp.extrato()