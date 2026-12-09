# 20261014040033 – Maria Cândida Xavier
# 20262014050001 – Bruno Teonácio dos Santos

from NetSimul import rede


# Verifica se um endereco IPv4 ta escrito certo
def valida_ip(ip):
    partes = ip.split(".")

    if len(partes) != 4:
        return False

    for parte in partes:
        if not parte.isdigit():
            return False

        numero = int(parte)

        if numero < 0 or numero > 255:
            return False

    return True


# Verifica se 2 IPs pertencem a msm rede
# Cada tupla tem o formato (ip, mascara).
def mesma_rede(t1, t2):
    ip1 = t1[0]
    mascara1 = t1[1]

    ip2 = t2[0]
    mascara2 = t2[1]

    if mascara1 != mascara2:
        return False

    partes1 = ip1.split(".")
    partes2 = ip2.split(".")

    if mascara1 == 8:
        if partes1[0] == partes2[0]:
            return True
        else:
            return False

    elif mascara1 == 16:
        if partes1[0] == partes2[0] and partes1[1] == partes2[1]:
            return True
        else:
            return False

    elif mascara1 == 24:
        if partes1[0] == partes2[0] and partes1[1] == partes2[1] and partes1[2] == partes2[2]:
            return True
        else:
            return False

    return False


# ve se a topologia possui os problemas pedidos
def verifica_topologia(rede):
    problemas = []
    ips_encontrados = []

    for equipamento in rede:
        nome = equipamento.get("nome", "")

        if nome == "":
            problemas.append("Equipamento com nome nao definido.")

        ips = equipamento.get("ips", [])
        rotas = equipamento.get("rotas", [])

        if not ips:
            problemas.append("IP nao definido para o equipamento " + str(nome) + ".")

        if not rotas:
            problemas.append("Rotas inexistentes para o equipamento " + str(nome) + ".")

        # Verifica os IPs, as mascaras e os enderecos duplicados.
        for interface in ips:
            ip = interface.get("ip", "")
            mascara = interface.get("mascara", 0)

            if not valida_ip(ip):
                problemas.append("IP invalido no equipamento " + str(nome) + ": " + str(ip))
            else:
                if ip in ips_encontrados:
                    problemas.append("IP duplicado: " + ip)
                else:
                    ips_encontrados.append(ip)

            if mascara not in [8, 16, 24]:
                problemas.append("Mascara errada no equipamento " + str(nome) + ": " + str(mascara))

        # ve se cada roteador indicado ta em uma rede do equipamento
        for rota in rotas:
            roteador = rota.get("roteador", "")
            roteador_encontrado = False

            if not valida_ip(roteador):
                problemas.append("IP de roteador invalido no equipamento " + str(nome) + ": " + str(roteador))
            else:
                for interface in ips:
                    ip = interface.get("ip", "")
                    mascara = interface.get("mascara", 0)

                    if valida_ip(ip) and mascara in [8, 16, 24]:
                        if mesma_rede((ip, mascara), (roteador, mascara)):
                            roteador_encontrado = True

                if not roteador_encontrado:
                    problemas.append("Roteador fora da rede do equipamento " + str(nome) + ": " + roteador)

            destino_rota = rota.get("destino", "")
            if not valida_ip(destino_rota):
                problemas.append("Destino de rota invalido no equipamento " + str(nome) + ": " + str(destino_rota))

    return problemas


# procura qual equipamento possui determinado endereco IP
def procura_equipamento(rede, ip):
    for equipamento in rede:
        for interface in equipamento.get("ips", []):
            if interface.get("ip") == ip:
                return equipamento

    return None


# procura uma rota que possa ser usada pra chegar ao IP de destino
def procura_rota(equipamento, ip_destino):
    # Primeiro procura a rota especifica mais longa (maior mascara).
    melhor_rota = None

    for rota in equipamento.get("rotas", []):
        mascara = rota.get("mascara", 0)
        destino_rota = rota.get("destino", "")

        if mascara in [8, 16, 24]:
            if mesma_rede((ip_destino, mascara), (destino_rota, mascara)):
                if melhor_rota is None or mascara > melhor_rota.get("mascara", 0):
                    melhor_rota = rota

    if melhor_rota is not None:
        return melhor_rota

    # Se nao encontrar uma rota especifica, procura a rota padrao.
    for rota in equipamento.get("rotas", []):
        if rota.get("mascara", 0) == 0:
            return rota

    return None


# ve se o destino pertence a alguma rede diretamente ligada ao equipamento
def destino_na_rede_local(equipamento, ip_destino):
    for interface in equipamento.get("ips", []):
        ip_atual = interface.get("ip", "")
        mascara = interface.get("mascara", 0)

        if mesma_rede((ip_atual, mascara), (ip_destino, mascara)):
            return True

    return False


# mostra o pacote recebido pelo equipamento de destino.
def mostra_pacote(pacote):
    print("\nPacote chegou ao destino!")
    print("Conteudo do pacote:")
    print(pacote)


# envia um pacote ICMP de erro, mas nunca cria ICMP pra outro ICMP
def envia_icmp(rede, ip_atual, pacote_original, mensagem):
    if pacote_original["proto"] == "ICMP":
        print("Pacote ICMP sem entrega. Nao sera gerado outro ICMP.")
        return

    pacote_icmp = {
        "origem": ip_atual,
        "destino": pacote_original["origem"],
        "ttl": 5,
        "proto": "ICMP",
        "dados": mensagem + " | Pacote original: " + str(pacote_original)
    }

    print("\nGerando pacote ICMP:", mensagem)
    envia_pacote(rede, pacote_icmp)


# Faz a simulacao do caminho percorrido pelo pacote
def envia_pacote(rede, pacote):
    ip_atual = pacote["origem"]

    print("\nIniciando envio do pacote", pacote["proto"])
    print("Origem:", pacote["origem"])
    print("Destino:", pacote["destino"])

    while True:
        equipamento = procura_equipamento(rede, ip_atual)

        if equipamento is None:
            print("Erro: equipamento do IP atual nao encontrado.")
            return

        # Se o IP atual ja e o destino, o pacote foi entregue.
        if ip_atual == pacote["destino"]:
            mostra_pacote(pacote)
            return

        # Primeiro verifica se o destino esta em uma rede diretamente conectada.
        if destino_na_rede_local(equipamento, pacote["destino"]):
            equipamento_destino = procura_equipamento(rede, pacote["destino"])

            if equipamento_destino is not None:
                proximo_ip = pacote["destino"]
            else:
                print("Erro: Sem rota para o host.")
                envia_icmp(rede, ip_atual, pacote, "Sem rota para o host")
                return

        else:
            # Se nao for uma rede local, procura uma rota.
            rota = procura_rota(equipamento, pacote["destino"])

            if rota is None:
                print("Erro: Sem rota para o host.")
                envia_icmp(rede, ip_atual, pacote, "Sem rota para o host")
                return

            proximo_ip = rota["roteador"]

        # Mostra cada mudanca do IP atual
        print("Salto:", ip_atual, "->", proximo_ip)
        ip_atual = proximo_ip

        # Diminui o TTL a cada salto
        pacote["ttl"] = pacote["ttl"] - 1

        if pacote["ttl"] <= 0:
            print("Erro: TTL excedido.")
            envia_icmp(rede, ip_atual, pacote, "TTL excedido")
            return


# pede os dados do pacote ao usuario
def leia_envio():
    print("\n--- Novo envio ---")
    ip_origem = input("IP de origem (ENTER para sair): ").strip()

    if ip_origem == "":
        return "", "", ""

    ip_destino = input("IP de destino: ").strip()
    dado = input("Dado a transmitir: ")

    return ip_origem, ip_destino, dado


# Programa principal.
def main():
    problemas = verifica_topologia(rede)

    if problemas:
        print("A topologia possui problemas:")
        for problema in problemas:
            print("-", problema)
        return

    print("Topologia verificada. Nenhum problema encontrado.")

    ip_origem, ip_destino, dado = leia_envio()

    # O laco termina apenas quando o IP de origem for vazio (ENTER)
    # Antes, o laco testava "dado": se o dado fosse vazio, o programa
    # encerrava sem processar o pacote.
    while ip_origem != "":
        if not valida_ip(ip_origem):
            print("IP de origem invalido.")
        elif not valida_ip(ip_destino):
            print("IP de destino invalido.")
        elif procura_equipamento(rede, ip_origem) is None:
            print("IP de origem nao existe.")
        else:
            pacote = {
                "origem": ip_origem,
                "destino": ip_destino,
                "ttl": 5,
                "proto": "IP",
                "dados": dado
            }

            envia_pacote(rede, pacote)

        ip_origem, ip_destino, dado = leia_envio()


if __name__ == "__main__":
    main()

#boa sorte pra entender isso teo, o codigozinho desgraçadokkkkkk