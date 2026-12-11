"""
Calculadora de Partidas Rankeadas
Desafio de Python da DIO.

Recebe a quantidade de vitórias e derrotas de um herói,
calcula o saldo (vitórias - derrotas) e define o nível
de acordo com a quantidade de vitórias.
"""

# Tabela de níveis: (limite máximo de vitórias, nome do nível).
# A lista está em ordem crescente; o primeiro limite que "couber"
# nas vitórias define o nível. Acima de 100 vitórias = Imortal.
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
    """Retorna o saldo de rankeadas: vitórias menos derrotas."""
    return vitorias - derrotas


def definir_nivel(vitorias):
    """Percorre a tabela de níveis e retorna o nível correspondente às vitórias."""
    for limite, nome_nivel in NIVEIS:
        if vitorias <= limite:
            return nome_nivel
    return NIVEL_MAXIMO


def calcular_rankeadas(vitorias, derrotas):
    """Função principal do desafio: recebe vitórias e derrotas e retorna (saldo, nível)."""
    saldo = calcular_saldo(vitorias, derrotas)
    nivel = definir_nivel(vitorias)
    return saldo, nivel


def ler_inteiro_nao_negativo(mensagem):
    """Pede um número ao usuário até que ele digite um inteiro maior ou igual a zero."""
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
