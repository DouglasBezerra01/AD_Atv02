# 5. Segundo maior elemento
def segundo_maior(lista):
    maior = segundo = float('-inf')
    for num in lista:
        if num > maior:
            segundo = maior
            maior = num
        elif num > segundo and num != maior:
            segundo = num
    return segundo

entrada_5 = [3, 7, 2, 9, 5]
saida_5 = segundo_maior(entrada_5)  # Saída esperada: 7
print("5. Segundo maior elemento:", saida_5)