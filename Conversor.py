#conversor Celsius para Fahrenheit
def celsius_para_fahrenheit(c):
    return (c * 9 / 5) + 32

#conversor Km para Milhas
def km_para_milhas(km):
    return km * 0.6

#conversor Kg para Libras
def kg_para_libras(kg):
    return kg * 2.2


while True:
    print("\n===## CONVERSOR ##===")
    print("1. Celsius para Fahrenheit")
    print("2. Km para Milhas")
    print("3. Kg para Libras")
    print("0. Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 0:
        print("A sair do programa...")
        break
    elif opcao == 1:
        c = float(input("Digite a temperatura em °C: "))
        resultado = celsius_para_fahrenheit(c)
        print(f"{c}°C equivale a {resultado:.2f}°F")

    elif opcao == 2:
        km = float(input("Digite a distância em km: "))
        resultado = km_para_milhas(km)
        print(f"{km} km equivale a {resultado:.2f} milhas")

    elif opcao == 3:
        kg = float(input("Qual o peso(kg): "))
        resultado = kg_para_libras(kg)
        print(f"{kg} kg equivale a {resultado:.2f} libras")
    else:
        print("Opção inválida! Tente novamente.")

