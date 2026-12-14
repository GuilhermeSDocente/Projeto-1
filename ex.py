#funções em python
def estatisticas(nums): 
    total = sum(nums)
    media = total / len(nums)
    return total,media

t,m = estatisticas([8,9,7])
print(f"Total: {t}, Média: {m} ")

t1, m1 = estatisticas([1])
print(f"Total: {t1}, Média: {m1} ")

def somar(a,b): return a + b
def subtrair(a,b): return a - b
def multiplicar(a,b): return a * b
def dividir(a,b):
    if b == 0: return "Erro: Não é possível dividir por zero"
    return a / b

while True:
    op = input("Operações da CALCULADORA(+-*/) ou 0 para sair: ")
    if op == "0": break
    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))
    if op == "+":
        print(f"Resultado : {somar(a,b)}")
    elif op == "-":
        print(f"Resultado : {subtrair(a,b)}")
    elif op == "*":
        print(f"Resultado : {multiplicar(a,b)}")
    elif op == "/":
        print(f"Resultado : {dividir(a,b)}")
