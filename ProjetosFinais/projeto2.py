# 20261014040033 – Maria Cândida Xavier
# 20262014050001 – Bruno Teonácio dos Santos

import hashlib # hash
from itertools import product # Produto cartesiano

# Senha alvo para o ataque de força bruta. 5 dígitos para não demorar uma eternidade para encontrar.
senha_alvo = "re26@"
hash = hashlib.sha256(senha_alvo.encode()).hexdigest() #esse encode ai é p converter em bytes, e o hexdigest p hexadecimal

# Letras (apenas minúsculas)
letras = "abcdefghijklmnopqrstuvwxyz"

# Números
numeros = "0123456789"

# Símbolos possíveis de serem usados em uma senha
caracteres = "!@#$%^&*()_+-=[]{}|;':\",./<>?"

# Opcoes de busca. Será digitado pelo usuário.
opcao = 0

# Lista de palavras obtida do arquivo dicionario.txt. Cada palavra é uma linha do arquivo.
# OBS: Como as senhas foram geradas anteriormente, não existem espaços em branco no inicio ou no fim de cada palavra.
caminho_arquivo = "ProjetosFinais/dicionario.txt"
try:
    with open(caminho_arquivo, "r") as arquivo:
        lista_palavras = [linha.strip() for linha in arquivo.readlines()]
except FileNotFoundError: #tratamento de erro ne bbs
    print("Erro: O arquivo de dicionário não foi encontrado. Verifique o caminho salvo na variável e tente novamente.")
    raise SystemExit
except PermissionError:
    print("Erro: Sem permissão para acessar o arquivo de dicionário. Verifique as permissões do arquivo e tente novamente.")
    raise SystemExit

def forca_bruta(alvo, opcoes, tamanho_maximo): #alvo é pra receber o hash, opçoes é 1,2,3 e tamanho max é o input do usuario

    # Verifica quais caracteres podem ser usados na senha com base na opção escolhida pelo usuário.
    if opcoes == 1:
        caracteres_possiveis = letras
    elif opcoes == 2:
        caracteres_possiveis = letras + numeros
    elif opcoes == 3:
        caracteres_possiveis = letras + numeros + caracteres

    # Contador de tentativas
    contador_tentativas = 0

    for tam in range(1, tamanho_maximo + 1):

        # Gera combinações somente com o tamanho definido em tam.
        # O itertools.product repete o conjunto de caracteres pelo tamanho da senha.
        #
        # Exemplo: Se caracteres_possiveis = "abc" e tam = 2, o produto
        # cartesiano gerará: ('a', 'a'), ('a', 'b'), ('a', 'c'), ('b', 'a'),
        # ('b', 'b'), ('b', 'c'), ('c', 'a'), ('c', 'b'), ('c', 'c').
        for tentativa in product(caracteres_possiveis, repeat=tam):

            # Incrementa o contador de tentativas
            contador_tentativas += 1

            # Concatena os caracteres para formar a senha
            senha_tentativa = ''.join(tentativa)

            # Calcula o hash da senha tentativa
            hash_tentativa = hashlib.sha256(senha_tentativa.encode()).hexdigest()

            # Compara o hash da tentativa com o hash alvo
            if hash_tentativa == alvo:
                print("Senha encontrada - {} - após {} tentativas.".format(senha_tentativa, contador_tentativas))
                return senha_tentativa
    
    print("Senha não encontrada usando o tamanho de senhas = {}.\n".format(tamanho_maximo))
    return None

def dicionario(alvo, lista_palavras):
    # Verifica cada palavra na lista de palavras e se o hash da palavra corresponde ao hash alvo.
    for palavra in lista_palavras:

        # Calcula o hash da palavra
        hash_palavra = hashlib.sha256(palavra.encode()).hexdigest()

        # Compara o hash da palavra com o hash alvo
        if hash_palavra == alvo:
            print("Senha encontrada - {} - no dicionário de senhas.".format(palavra))
            return palavra

    print("Senha não encontrada no dicionário de senhas.\n")
    return None

# Código principal.
while 1 == 1:
    print("Senha de teste gerada, favor usar uma das opções abaixo para tentar descobri-la.")
    print("OBS: As opções de força bruta podem demorar, tenha paciência.")
    print("1 - Força bruta - Apenas letras")
    print("2 - Força bruta - Letras e números")
    print("3 - Força bruta - Letras, números e símbolos")
    print("4 - Dicionário de palavras")
    print("5 - Sair")

    opcao = input("Digite a opção desejada: ")
    resultado = None

    if not opcao.isnumeric():
        print("Opção inválida. Tente novamente.\n")
    else:
        opcao = int(opcao)

        if opcao in [1, 2, 3]:
            tamanho_max_senhas = input("Digite o tamanho máximo das senhas a serem testadas (número de caracteres): ")

            if not tamanho_max_senhas.isnumeric() or int(tamanho_max_senhas) <= 0:
                print("Tamanho inválido. Tente novamente.\n")
            else:
                resultado = forca_bruta(hash, opcao, int(tamanho_max_senhas)) #aqui ele tenta pela aquela 1 funçao la
        elif opcao == 4: #aqui é quando num da certo
            resultado = dicionario(hash, lista_palavras)
        elif opcao == 5: #num da certo dnv
            break #parô
        else: 
            print("Opção inválida. Tente novamente.\n")

    # Caso alguma das duas funções retorne um resultado (ou seja, a senha foi encontrada), o loop principal é interrompido.
    if resultado:
        break