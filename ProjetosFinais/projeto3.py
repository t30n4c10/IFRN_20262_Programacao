import hashlib # hash
from itertools import product # Produto cartesiano

# Senha alvo para o ataque de força bruta. 5 dígitos apenas para que o programa rode mais rápido.
senha_alvo = hashlib.sha256("re26@".encode()).hexdigest()

# Tamanho máximo das senhas a serem testadas
tamanho_max = 5

# Letras
letras = "abcdefghijklmnopqrstuvwxyz"

# Números
numeros = "0123456789"

# Símbolos possíveis de serem usados em uma senha
caracteres = "!@#$%^&*()_+-=[]{}|;':\",./<>?"

# Opcoes de busca. Será digitado pelo usuário.
opcao = 0

# Lista de palavras a ser digitada pelo usuário. Veja a funcao "dicionario".
lista_palavras = []

def forca_bruta(alvo, opcoes, tamanho_maximo):

    # Itera sobre todos os tamanhos possíveis de senha
    for tamanho in range(1, tamanho_maximo + 1):

        # Verifica quais caracteres podem ser usados na senha com base na opção escolhida pelo usuário.
        if opcoes == 1:
            caracteres_possiveis = letras
        elif opcoes == 2:
            caracteres_possiveis = letras + numeros
        elif opcoes == 3:
            caracteres_possiveis = letras + numeros + caracteres

        # Contador de tentativas
        contador_tentativas = 0

        # Gera todas as combinações possíveis de caracteres para o tamanho atual
        # O itertools.product é usado para gerar o produto cartesiano dos caracteres possíveis,
        # repetido pelo tamanho da senha.
        #
        # Exemplo: Se caracteres_possiveis = "abc" e tamanho = 2, o produto cartesiano gerará:
        # ('a', 'a'), ('a', 'b'), ('a', 'c'), ('b', 'a'), ('b', 'b'), ('b', 'c'), ('c', 'a'), ('c', 'b'), ('c', 'c')
        for tentativa in product(caracteres_possiveis, repeat=tamanho):

            # Incrementa o contador de tentativas
            contador_tentativas += 1

            # Teste. Apenas para visualizar o resultado do product.
            #print(tentativa)

            # Concatena os caracteres para formar a senha
            senha_tentativa = ''.join(tentativa)

            # Calcula o hash da senha tentativa
            hash_tentativa = hashlib.sha256(senha_tentativa.encode()).hexdigest()

            # Compara o hash da tentativa com o hash alvo
            if hash_tentativa == alvo:
                print("Senha encontrada - {} - após {} tentativas.".format(senha_tentativa, contador_tentativas))
                return senha_tentativa
        
    print("Senha não encontrada.")
    return None

def dicionario(alvo, str, lista_palavras):

    # Verifica se o string fornecido pelo usuário é igual ao hash alvo. Se for, a senha foi encontrada.
    # Se não for, adiciona a string à lista de palavras e continua a busca.
    if hashlib.sha256(str.encode()).hexdigest() == alvo:
        print("Senha encontrada - {} - após {} tentativas.".format(str,len(lista_palavras) + 1))
        return str
    else:
        lista_palavras.append(str)
        return None

# Código principal.
while 1 == 1:
    print("Escolha uma opção de busca:")
    print("OBS: As opções de força bruta podem demorar, tenha paciência.")
    print("1 - Força bruta - Apenas letras")
    print("2 - Força bruta - Letras e números")
    print("3 - Força bruta - Letras, números e símbolos")
    print("4 - Dicionário de palavras")
    print("5 - Sair")

    opcao = int(input("Digite a opção desejada: "))
    resultado = None

    if opcao == 5:
        break
    elif opcao in [1, 2, 3]:
        resultado = forca_bruta(senha_alvo, opcao, tamanho_max)
    elif opcao == 4:
        while 1 == 1:
            teste = input("Digite a senha que deseja testar (ou pressione Enter para sair): ")
            if teste == '':
                break
            if len(teste) > tamanho_max:
                print("O tamanho da senha não é válido. Tente novamente.")
            else:
                resultado = dicionario(senha_alvo, teste, lista_palavras)
                if resultado:
                    break

    # Caso alguma das duas funções retorne um resultado (ou seja, a senha foi encontrada), o loop principal é interrompido.
    if resultado:
        break

    else:
        print("Opção inválida. Tente novamente.")