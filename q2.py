# 2. Fatorial [recursão]
def fatorial(n):
    if n == 0:
        return 1
    return n * fatorial(n - 1)

entrada_2 = 5
saida_2 = fatorial(entrada_2)  # Saída esperada: 120
