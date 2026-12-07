class Livro:
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponivel = True

    def emprestar(self):
        if self.disponivel == False:
            print(f" O livro {self.titulo} já está emprestado")
            return False
        self.disponivel = False
        print(f"Livro {self.titulo} emprestado")
        return True

    def devolver(self):
        self.disponivel = True
        print(f"Livro '{self.titulo}' devolvido\n")

    def descricao(self):
        if self.disponivel:
            status = "Disponível"
        else:
            status = "Emprestado"
        print("="*80)
        print(f"O livro '{self.titulo}', de {self.autor} — status: {status}")
        print("="*80)

class Usuario:
    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula
        self.limite = 1
        self.emprestados = []

    def pegar_livro(self, livro):
        if len(self.emprestados) >= self.limite:
            print(f"{self.nome} já atingiu o limite permitido de empréstimos")
            return False
        if livro.emprestar():
            self.emprestados.append(livro)
            return True
        return False
    
    def devolver_livro(self, livro):
        if livro not in self.emprestados:
            print(f"Livro '{livro.titulo}' não encontrado")
            return False
        self.emprestados.remove(livro)
        livro.devolver()
        return True

class Aluno(Usuario):
    def __init__(self, nome, matricula):
        super().__init__(nome, matricula)
        self.limite = 2

class Professor(Usuario):
    def __init__(self, nome, matricula):
        super().__init__(nome, matricula)
        self.limite = 5


livro1 = Livro("O Hobbit", "J. R. R. Tolkien", 111111)
livro2 = Livro("A Batalha do Apocalipse", "Eduardo Spohr", 222222)
livro3 = Livro("Harry Potter e a Pedra Filosofal", "J. K. Rowling", 333333)
livro4 = Livro("Nunca Minta", "Freida McFadden", 444444)
aluno1 = Aluno("Pedro", 123)

catalogo = [livro1,livro2,livro3,livro4]
usuarios = [aluno1]

aluno1.pegar_livro(livro1)
aluno1.pegar_livro(livro2)
aluno1.pegar_livro(livro3)
livro1.descricao()
aluno1.devolver_livro(livro1)

def buscar_usuario(nome):
    for u in usuarios:
        if u.nome == nome:
            return u
    else: 
        print("Usuário não encontrado.")


def buscar_livro(titulo):
    for l in catalogo:
        if l.titulo == titulo:
            return l
    else: 
        print("Livro não encontrado.")



while True:
    print("\n--- SISTEMA DE BIBLIOTECA ---")
    print("1- Listar catálogo de livros")
    print("2- Emprestar livro")
    print("3- Devolver livro")
    print("4- Cadastrar novo usuário")
    print("5- Cadastrar novo livro")
    print("6- Consultar empréstimos de um usuário")
    print("0- Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        if not catalogo:
            print("Nenhum livro cadastrado.")
        for livro in catalogo:
            livro.descricao()

    elif opcao == "2":
        nome = input("Digite o nome do usuário: ")
        titulo = input("Digite o nome do livro: ")
        usuario = buscar_usuario(nome)
        livro = buscar_livro(titulo)
        usuario.pegar_livro(livro)

    elif opcao == "3":
        nome = input("Digite o nome do usuário: ")
        titulo = input("Digite o nome do livro: ")
        usuario = buscar_usuario(nome)
        livro = buscar_livro(titulo)
        usuario.devolver_livro(livro)

    elif opcao == "4":
        nome = input("Nome do usuário: ")
        matricula = int(input("Matrícula (apenas números): "))
        tipo = int(input("Tipo (1 - Aluno | 2 - Professor): "))
        if tipo == 1:
            usuarios.append(Aluno(nome, matricula))
        elif tipo == 2:
            usuarios.append(Professor(nome, matricula))
        else:
            print("Tipo de usuário inválido. Escolha 1 ou 2.")
        print(f"Usuário '{nome}' cadastrado com sucesso!")

    elif opcao == "5":
        titulo = input("Título do livro: ")
        autor = input("Autor do livro: ")
        isbn = int(input("ISBN (apenas números): "))
        catalogo.append(Livro(titulo, autor, isbn))
        print(f"Livro '{titulo}' cadastrado com sucesso!")

    elif opcao == "6":
        nome = input("Digite o nome do usuário: ")
        usuario = buscar_usuario(nome)
        print(f"\nEmpréstimos de {usuario.nome} ({len(usuario.emprestados)}/{usuario.limite}):")
        if not usuario.emprestados:
            print("- Nenhum livro emprestado no momento.")
        else:
            for livro in usuario.emprestados:
                print(f"- {livro.titulo} (ISBN: {livro.isbn})")

    elif opcao == "0":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida! Escolha um número entre 0 e 6.")