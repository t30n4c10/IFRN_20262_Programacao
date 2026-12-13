# 20261014040033 – Maria Cândida Xavier
# 20262014050001 – Bruno Teonácio dos Santos

def calcula_dv(digitos, fatores):

    resultado = []

    for i, dig in enumerate(digitos):
        resultado.append(int(dig) * fatores[i])

    soma = sum(resultado)
    resto = soma % 11

    if resto >= 2:
        dv = 11 - resto
    else:
        dv = 0

    return dv


def valida_cpf(cpf):

    # Retira os caracteres não numéricos do CPF.
    cpf = cpf.replace('.', '').replace('-', '')

    # Verifica se o CPF possui 11 dígitos.
    if len(cpf) != 11 or not cpf.isdigit():
        return print("CPF {} inválido: O CPF deve conter 11 dígitos numéricos.".format(cpf))

    # Verifica se todos os dígitos são iguais.
    if cpf == cpf[0] * 11:
        return print("CPF {} inválido: Todos os dígitos do CPF são iguais.".format(cpf))

    # Calcula os dois dígitos verificadores.
    dv1 = calcula_dv(list(cpf[:9]), [10,9,8,7,6,5,4,3,2])
    dv2 = calcula_dv(list(cpf[:9] + str(dv1)), [11,10,9,8,7,6,5,4,3,2])

    print("Dígitos verificadores calculados: {} e {}".format(dv1, dv2))

    # Compara os dígitos calculados com os informados.
    if cpf[-2:] == str(dv1) + str(dv2):
        print("O CPF {} é válido!".format(cpf))
    else:
        print("O CPF {} é inválido...".format(cpf))


cpf = input("Digite o CPF: ")
valida_cpf(cpf)