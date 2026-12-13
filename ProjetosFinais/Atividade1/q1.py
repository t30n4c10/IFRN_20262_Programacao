# 20261014040033 – Maria Cândida Xavier
# 20262014050001 – Bruno Teonácio dos Santos

def soma_numeros_impares_cartao(numeros):
    return sum(numeros)


def soma_numeros_pares_cartao(numeros):
    soma = 0

    for num in numeros:
        valor = num * 2

        # Se o valor for maior que 9, somamos seus dígitos.
        if valor > 9:
            soma += sum(int(digit) for digit in str(valor))
        else:
            soma += valor

    return soma


def valida_luhn(num_cartao):
    num_pares = []
    num_impares = []

    if not num_cartao.isdigit():
        print("O número do cartão deve conter apenas dígitos.")
        return False

    # Percorremos o número da direita para a esquerda, pois o algoritmo de Luhn considera os dígitos nessa ordem.
    for i, num in enumerate(reversed(num_cartao)):
        if i % 2 == 0:
            num_impares.append(int(num))
        else:
            num_pares.append(int(num))

    soma_impares = soma_numeros_impares_cartao(num_impares)
    soma_pares = soma_numeros_pares_cartao(num_pares)

    soma_total = soma_impares + soma_pares

    if soma_total % 10 == 0:
        print("O cartão de número {} é válido.".format(num_cartao))
        return True
    else:
        print("O cartão de número {} não é válido.".format(num_cartao))
        return False


num_cartao = input("Digite o número do cartão de crédito (somente números): ")
valida_luhn(num_cartao)