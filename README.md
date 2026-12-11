# 🎮 Calculadora de Partidas Rankeadas

Desafio de projeto em Python da [DIO](https://www.dio.me/).
O programa recebe a quantidade de **vitórias** e **derrotas** de um herói, calcula o **saldo de rankeadas** e informa o **nível** em que ele está.

## 📋 Regras

**Saldo** = vitórias − derrotas

**Nível** (definido pela quantidade de vitórias):

| Vitórias     | Nível     |
|--------------|-----------|
| até 10       | Ferro     |
| 11 a 20      | Bronze    |
| 21 a 50      | Prata     |
| 51 a 80      | Ouro      |
| 81 a 90      | Diamante  |
| 91 a 100     | Lendário  |
| 101 ou mais  | Imortal   |

> **Observação:** o enunciado original diz "menor do que 10 = Ferro" e "entre 11 e 20 = Bronze", o que deixaria o valor **10** sem nível. Aqui, 10 vitórias foi considerado **Ferro**.

## 🧠 Conceitos utilizados

- **Variáveis** – guardam vitórias, derrotas, saldo e nível
- **Operadores** – subtração para o saldo e comparação (`<=`, `<`) para os níveis
- **Laços de repetição** – `for` para percorrer a tabela de níveis e `while` para validar a entrada e permitir calcular vários heróis
- **Estruturas de decisão** – `if/else` para escolher o nível e validar os valores digitados
- **Funções** – `calcular_saldo`, `definir_nivel` e `calcular_rankeadas` (que retorna o resultado para uma variável, como pede o desafio)

## ▶️ Como executar

Requisito: Python 3.6 ou superior (por causa das f-strings).

```bash
python calculadora_rankeadas.py
```

Exemplo de uso:

```
=== Calculadora de Partidas Rankeadas ===
Quantidade de vitórias: 60
Quantidade de derrotas: 15
O Herói tem de saldo de 45 está no nível de Ouro

Calcular outro herói? (s/n): n
Até a próxima partida!
```

## ✅ Testes

Os testes usam o `unittest`, que já vem com o Python:

```bash
python -m unittest -v
```

Eles verificam o cálculo do saldo (positivo, negativo e zero) e os limites de todos os níveis.

## 📁 Estrutura

```
calculadora-rankeadas/
├── calculadora_rankeadas.py       # código principal
├── test_calculadora_rankeadas.py  # testes automatizados
└── README.md
```
