# 20261014040033 – Maria Cândida Xavier
# 20262014050001 – Bruno Teonácio dos Santos

import random

# Lista de 100 palavras de 5 letras (sem acentos).
# Serve tanto como conjunto de palavras secretas quanto pra palpites validos
palavra = [
    "maria", "maris", "meuri", "maira", "mania", "monte", "matar", "minta", "morre", "mutar",
    "mundo", "macau", "madre", "máfia", "magia", "mágoa", "magra", "maior", "males", "malha",
    "malva", "1. mamãe", "manca", "manco", "manda", "mande", "mando", "manga", "manha", "manhã",
    "mansa", "morte", "manta", "mapas", "marca", "marco", "março", "marés", "terra", "unido",
    "mares", "marte", "matai", "matiz", "média", "medir", "médio", "medos", "meias", "meiga",
    "meios", "melão", "mesas", "melar", "menos", "mútuo", "metal", "metas", "meter", "metro",
    "mexer", "milho", "mimos", "minha", "minas", "misto", "mitos", "miúdo", "moças", "modal",
    "modem", "moeda", "moído", "monge", "morda", "morar", "mosca", "motim", "motos", "múmia",
    "murro", "musgo", "musas", "museu", "macia", "maçãs", "macas", "mudou", "mugia", "mulas",
    "miado", "mijar", "mercê", "míope", "miolo", "mirim", "massa", "morsa", "mouca", "manje",
]


# Retorna True se o palpite tiver 5 letras e teja na lista de palavras.
def palpite_valido(palpite, palavras):
    if len(palpite) != 5:
        return False

    if palpite not in palavras:
        return False

    return True


# compara o palpite com a palavra secreta
# Retorna uma lista com 'verde', 'amarelo' ou 'cinza' pra cada letra.
def avalia_palpite(palpite, alvo):
    resultado = ["cinza", "cinza", "cinza", "cinza", "cinza"]

    # usadas[j] diz se a letra j da palavra secreta ja foi "gasta".
    usadas = [False, False, False, False, False]

    # Passo 1: marca as verdes (letra certa no lugar certo)
    for i in range(5):
        if palpite[i] == alvo[i]:
            resultado[i] = "verde"
            usadas[i] = True

    # Passo 2: marca as amarelas (letra certa no lugar errado
    # So usa letras da palavra secreta que ainda n foram gastadas
    for i in range(5):
        for j in range(5):
            if resultado[i] == "cinza" and usadas[j] == False and palpite[i] == alvo[j]:
                resultado[i] = "amarelo"
                usadas[j] = True

    return resultado


# Mostra um palpite com cores
def mostra_palpite(palpite, resultado):
    for i in range(5):
        if resultado[i] == "verde":
            cor = "\033[42;30m"
        elif resultado[i] == "amarelo":
            cor = "\033[43;30m"
        else:
            cor = "\033[100;97m"

        print(cor + " " + palpite[i].upper() + " " + "\033[0m", end="")

    print()


# Mostra todos os palpites feitos ate agora
def mostra_historico(palpites, resultados):
    print()
    for k in range(len(palpites)):
        mostra_palpite(palpites[k], resultados[k])
    print()


# Programa principal do joguinho
def jogo():
    alvo = random.choice(palavra)

    palpites = []
    resultados = []
    acertou = False

    print("=== TERMOO ===")
    print("Descubra a palavra de 5 letras em 6 tentativas.")
    print("Verde: letra certa no lugar certo.")
    print("Amarelo: a letra existe, mas em outra posicao.")
    print("Cinza: a letra nao existe na palavra.")

    while len(palpites) < 6 and acertou == False:
        numero = len(palpites) + 1
        tentativa = input("\nTentativa " + str(numero) + "/6: ")
        tentativa = tentativa.strip().lower()

        if len(tentativa) != 5:
            print("Palpite invalido: digite exatamente 5 letras.")
        elif not palpite_valido(tentativa, palavra):
            print("Palpite invalido: essa palavra nao esta na lista.")
        else:
            resultado = avalia_palpite(tentativa, alvo)
            palpites.append(tentativa)
            resultados.append(resultado)
            mostra_historico(palpites, resultados)

            if tentativa == alvo:
                acertou = True

    if acertou:
        print("Parabens! Voce acertou em", len(palpites), "tentativa(s).")
    else:
        print("Fim de jogo! A palavra secreta era:", alvo.upper())


jogo()
