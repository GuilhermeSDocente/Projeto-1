class Turma:
    def __init__(self, turma):
        self.turma = turma
        self.alunos = []
        self.notas = []
 
    def adicionar_aluno(self, nome, nota):
        self.alunos.append(nome)
        self.notas.append(nota)
 
    def media_turma(self):
        if len(self.notas) == 0:
            return 0
        else:
            return sum(self.notas) / len(self.notas)
 
    def melhor_aluno(self):
        melhor_indice = 0
        for i in range(1, len(self.notas)):
            if self.notas[i] > self.notas[melhor_indice]:
                melhor_indice = i
        return self.alunos[melhor_indice]
        # indice = self.notas.index(max(self.notas))
        # return self.alunos[indice]
 
    def exibir_turma(self):
        print(f"Turma: {self.turma}")
        for i in range(len(self.alunos)):
            print(f"  {self.alunos[i]} — Nota: {self.notas[i]:.1f}")
