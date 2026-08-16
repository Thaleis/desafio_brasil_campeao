geraçoes = []
sexos = []
praticas = []
opinioes = []
booleanos = ['SIM', 'NAO']
sexos_validos = ["MASCULINO", "FEMININO"]
geraçoes_validas = ["X", "Y", "Z"]



def inicio():
    while True:
        rsp = input("Deseja iniciar?").upper()
        if rsp == "SIM":
            pesquisa()
        elif rsp == "NAO" or rsp == "NÃO":
            print("Encerrando o sistema...")
            break
        else:
            print("Resposta invalida!!")
def reinicio():
    while True:
        print("Deseja iniciar uma nova pesquisa? ")
        resposta = input("- ").upper()
        if resposta == "SIM":
            break

        elif resposta == "NAO":
            print("Encerrando o programa...")
            break
        else:
            print("Opção inválida! Digite 'sim' ou 'nao'.")

def pesquisa():
    geracaox_sim = 0
    geracaoy_sim = 0
    geracaoz_sim = 0
    sexf_sim = 0
    sexm_sim = 0
    pratis_sim = 0
    pratin_sim = 0
    
    #Coleta_dos_dados
    print("Quantas pessoas fazem parte da pesquisa?")
    qtd_pessoas = int(input("- "))
    for i in range(qtd_pessoas):
        print(f"\nPessoa {i + 1}:")
        while True:
            geraçao = input("Digite sua geração (X, Y, Z): ").upper()
            if geraçao in geraçoes_validas:
                geraçoes.append(geraçao)
                break
            else:
                print("Geração inválida! Digite 'X', 'Y' ou 'Z'.")
        while True:
            sexo = input("Digite seu sexo (MASCULINO ou FEMININO): ").upper()
            if sexo in sexos_validos:
                sexos.append(sexo)
                break
            else:
                print("Sexo inválido! Digite MASCULINO ou FEMININO.")
        while True:
            pratica = input(
                "Você pratica ou já praticou esportes?: ").upper()
            if pratica in booleanos:
                praticas.append(pratica)
                break
            else:
                print("Opção inválida! Digite 'sim' ou 'nao'.")
        while True:
            opiniao = input("O Brasil sera campeão da Copa do Mundo de 2030?: ").upper()
            if opiniao in booleanos:
                opinioes.append(opiniao)
                break
            else:
                print("Opção inválida! Digite 'sim' ou 'nao'.")
    print(geraçoes)
    print(sexos)
    print(praticas)
    print(opinioes)
    #tratamento_dos_dados
    for j in range (len(geraçoes) - 1):
        if geraçoes[j] == "Z" and opinioes[j] == "SIM":
            geracaoz_sim += 1
        if geraçoes[j] == "Y" and opinioes [j] =="SIM":
            geracaoy_sim += 1
        if geraçoes[j] == "X" and opinioes[j] == "SIM":
            geracaox_sim += 1
    for k in range (len(sexos) - 1):
        if sexos[k] == "MASCULINO" and opinioes[k] == "SIM":
            sexm_sim += 1
        if sexos[k] == "FEMININO" and opinioes[k] == "SIM":
            sexf_sim =+ 1
    for l in range (len(praticas) - 1 ):
        if praticas[l] == "SIM" and opinioes[l] == "SIM":
            pratis_sim += 1
        if praticas[l] == "NAO" or praticas[l] == "NÃO" and opinioes[l] == "SIM":
            pratin_sim += 1
    print("Segundo a pesquisa:")
    print(f"{((geracaox_sim / len(geraçoes)) * 100)}% da geraçao X acredita no hexa.")
    print(f"{((geracaoy_sim / len(geraçoes)) * 100)}% da geraçao Y acredita no hexa.")
    print(f"{((geracaoz_sim / len(geraçoes)) * 100)}% da geraçao Z acredita no hexa.")
    print("-" * 30)
    print(f"{((sexf_sim / len(sexos)) * 100) }% das mulheres acreditam no hexa.")
    print(f"{((sexm_sim / len(sexos)) * 100) }% dos homens acreditam no hexa.")
    print("-" * 30)
    print(f"{((pratis_sim / len(praticas)) * 100)} dos praticantes de esportes acham que ganhamos")
    print(f"{((pratin_sim / len(praticas)) * 100)} dos nao praticantes de esportes acham que ganhamos")



inicio()

