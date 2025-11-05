import math

def imprimir_menu():
    print("\n" + "=" * 60)
    print("        🟦 CALCULADORA DE PERÍMETROS (VERSÃO ROBUSTA) 🟦")
    print("=" * 60)
    print("1 - Quadrado")
    print("2 - Retângulo")
    print("3 - Triângulo")
    print("4 - Círculo")
    print("5 - Paralelepípedo (explicação)")
    print("6 - Cilindro (explicação)")
    print("7 - Esfera (explicação)")
    print("0 - Sair")
    print("=" * 60)

def ler_opcao():
    escolha = input("Escolha uma opção (0-7): ").strip()
    return escolha

def ler_numero(prompt):
    s = input(prompt).strip()
    try:
        return float(s)
    except ValueError:
        return None

def mostrar_explicacao_paralelepipedo():
    print("\n👉 Paralelepípedo (sólido 3D)")
    print("⚠️  O paralelepípedo é um sólido (3D) e NÃO possui perímetro.")
    print("No paralelepípedo calculam-se: Área total e Volume.")
    print("Fórmulas:")
    print(" - Área total = 2*(l*w + l*h + w*h)")
    print(" - Volume = l * w * h")

def mostrar_explicacao_cilindro():
    print("\n👉 Cilindro (sólido 3D)")
    print("⚠️  O cilindro é um sólido (3D) e NÃO possui perímetro.")
    print("Fórmulas:")
    print(" - Área total = 2 * π * r * (r + h)")
    print(" - Volume = π * r² * h")

def mostrar_explicacao_esfera():
    print("\n👉 Esfera (sólido 3D)")
    print("⚠️  A esfera é um sólido (3D) e NÃO possui perímetro.")
    print("Fórmulas:")
    print(" - Área total = 4 * π * r²")
    print(" - Volume = (4/3) * π * r³")

def pausar():
    input("\nPressione ENTER para voltar ao menu...")

def main():
    while True:
        imprimir_menu()
        opcao = ler_opcao()

        if opcao == "0":
            print("\nEncerrando o programa. Até breve!")
            break

        if opcao == "1":
            print("\n--- Quadrado ---")
            lado = ler_numero("Informe o lado (cm): ")
            if lado is None:
                print("Valor inválido.")
            else:
                per = 4 * lado
                print(f"Perímetro do quadrado: {per:.2f} cm")
            pausar()

        elif opcao == "2":
            print("\n--- Retângulo ---")
            base = ler_numero("Base (cm): ")
            altura = ler_numero("Altura (cm): ")
            if base is None or altura is None:
                print("Valores inválidos.")
            else:
                per = 2 * (base + altura)
                print(f"Perímetro do retângulo: {per:.2f} cm")
            pausar()

        elif opcao == "3":
            print("\n--- Triângulo ---")
            a = ler_numero("Lado A (cm): ")
            b = ler_numero("Lado B (cm): ")
            c = ler_numero("Lado C (cm): ")
            if a is None or b is None or c is None:
                print("Valores inválidos.")
            else:
                per = a + b + c
                print(f"Perímetro do triângulo: {per:.2f} cm")
            pausar()

        elif opcao == "4":
            print("\n--- Círculo ---")
            r = ler_numero("Raio (cm): ")
            if r is None:
                print("Valor inválido.")
            else:
                per = 2 * math.pi * r
                print(f"Perímetro (circunferência): {per:.2f} cm")
            pausar()

        elif opcao == "5":
            mostrar_explicacao_paralelepipedo()
            pausar()

        elif opcao == "6":
            mostrar_explicacao_cilindro()
            pausar()

        elif opcao == "7":
            mostrar_explicacao_esfera()
            pausar()

        else:
            print("\nOpção inválida. Digite um número entre 0 e 7.")
            pausar()

if __name__ == "__main__":
    main()
