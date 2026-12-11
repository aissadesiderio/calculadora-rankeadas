NIVEIS = [
    (10, "Ferro"),
    (20, "Bronze"),
    (50, "Prata"),
    (80, "Ouro"),
    (90, "Diamante"),
    (100, "Lendário"),
]
NIVEL_MAXIMO = "Imortal"


def calcular_saldo(vitorias, derrotas):
    return vitorias - derrotas


def definir_nivel(vitorias):
    for limite, nome_nivel in NIVEIS:
        if vitorias <= limite:
            return nome_nivel
    return NIVEL_MAXIMO


def calcular_rankeadas(vitorias, derrotas):
    saldo = calcular_saldo(vitorias, derrotas)
    nivel = definir_nivel(vitorias)
    return saldo, nivel


def ler_inteiro_nao_negativo(mensagem):
    while True:
        entrada = input(mensagem).strip()
        try:
            numero = int(entrada)
        except ValueError:
            print("Valor inválido. Digite um número inteiro.")
            continue

        if numero < 0:
            print("O valor não pode ser negativo.")
        else:
            return numero


def main():
    print("=== Calculadora de Partidas Rankeadas ===")

    continuar = "s"
    while continuar == "s":
        vitorias = ler_inteiro_nao_negativo("Quantidade de vitórias: ")
        derrotas = ler_inteiro_nao_negativo("Quantidade de derrotas: ")

        saldo_vitorias, nivel = calcular_rankeadas(vitorias, derrotas)

        print(f"O Herói tem de saldo de {saldo_vitorias} está no nível de {nivel}")

        continuar = input("\nCalcular outro herói? (s/n): ").strip().lower()

    print("Até a próxima partida!")


if __name__ == "__main__":
    main()
