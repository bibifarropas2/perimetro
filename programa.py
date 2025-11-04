import math

def menu():
    print("\n=== CÁLCULO DE PERÍMETROS ===")
    print("1 - Quadrado")
    print("2 - Retângulo")
    print("3 - Triângulo")
    print("4 - Círculo")
    print("0 - Sair")

while True:
    menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "0":
        print("Encerrando o programa... Até logo!")
        break

    elif opcao == "1":
        lado = float(input("Lado do quadrado: "))
        perimetro = 4 * lado
        print(f"Perímetro do quadrado = {perimetro:.2f} unidades")

    elif opcao == "2":
        base = float(input("Base: "))
        altura = float(input("Altura: "))
        perimetro = 2 * (base + altura)
        print(f"Perímetro do retângulo = {perimetro:.2f} unidades")

    elif opcao == "3":
        base = float(input("Base: "))
        altura = float(input("Altura: "))
        lado1 = float(input("Lado 1: "))
        lado2 = float(input("Lado 2: "))
        perimetro = base + lado1 + lado2
        print(f"Perímetro do triângulo = {perimetro:.2f} unidades")

    elif opcao == "4":
        raio = float(input("Raio: "))
        perimetro = 2 * math.pi * raio
        print(f"Perímetro do círculo = {perimetro:.2f} unidades")

    else:
        print("❌ Opção inválida. Tente novamente.")
