from tabuleiro import criar_tabuleiro, mostrar_tabuleiro, posicao_valida, mover_peca
from tabuleiro import peoes, torres, cavalos, bispos, damas, reis
from pecas_linha import movimento_torre, movimento_bispo, movimento_dama, caminho_livre
from capturas import movimento_rei, movimento_cavalo, mesma_cor, capturar_peca, captura_permitida
from peao import movimento_peao, promocao_peao, controlar_turno, trocar_turno

def texto_para_posicao(texto: str) -> tuple:
    """
    Converte a casa do tabuleiro na posição da matriz

    Parâmetros:
        texto (str): casa escrita como letra (a-h) + número (1-8)

    Return:
        tupla (linha, coluna) ou None
    """
    if len(texto) != 2: #confere se o jogador digitou só 2 caracteres (a8)
        return None
    letras = 'abcdefgh'
    numeros = '12345678'

    coluna = None #guarda a coluna encontrada
    for i in range(8):
        if texto[0] == letras[i]:
            coluna = i

    linha = None #guarda a linha encontrada
    for i in range(8)
        if texto[1] == numeros[i]:
            linha = 7 - i #linha da Dmatriz: 0(8)1(7)2(6)3(5)4(4)5(3)6(2)7(1)

    if coluna is None or linha is None: #caso a letra ou número seja inválido
        return None

    return (linha, coluna)

def posicao_para_texto(posicao: tuple) -> str:
    """
    Converte uma posição da matriz em casa do tabuleiro

    Parâmetros:
        posicao (tupla): (linha, coluna)

    Return:
        str
    """
    letras = 'abcdefgh'
    return letras[posicao[1]] + str(8 - posicao[0])

def ler_jogada(entrada: str) -> tuple:
    """
    Lê o que o jogador digitou e separa em origem e destino. Tira da digitação os espaços, traços e vírgulas.

    Parâmetros:
        entrada (str): texto digitado

    Return:
        str
    """
    #deixa tudo minúsculo e retira espaços, traços e vírgulas
    limpo = entrada.lower().replace(' ', '').replace('-', '').replace(',', '')
    if len(limpo) != 4:
        return None
    origem = texto_para_posicao(limpo[0:2])
    destino = texto_para_posicao(limpo[2:4])
    if origem is None or destino is None:
        return None
    return (origem, destino)

def nome_da_peca(peca: str) -> str:
    """
    Devolve o nome da peça

    Parâmetros:
        peca (str): desenho da peça

    Return:
        str
    """
    if peca in peoes:
        return 'Peão'
    if peca in torres:
        return 'Torre'
    if peca in cavalos:
        return 'Cavalo'
    if peca in bispos:
        return 'Bispo'
    if peca in damas:
        return 'Dama'
    if peca in reis:
        return 'Rei'
    return 'Casa vazia'

def descrever_casa(tabuleiro: list, posicao: tuple) -> str:
    """
    Descreve a peça de uma casa

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        posicao (tupla): linha e coluna

    Return:
        str
    """
    peca = tabuleiro[posicao[0]][posicao[1]] #guarda a peça que está na casa
    return nome_da_peca(peca) + ' ' + peca + ' em ' + posicao_para_texto(posicao) #ex: Dama ♕ em h5

def lista_de_casas(tabuleiro: list, destinos: list) -> str:
    """
    Escreve as casas permitidas para a peça de origem avançar em texto

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        destinos (lista): posições (linha, coluna)

    Return:
        str
    """
    textos = []
    for destino in destinos:
        texto = posicao_para_texto(destino)
        textos.append(texto)
    return ", ".join(textos)

def texto_do_xeque(tabuleiro: list, turno: str) -> str:
    """
    Mostra o aviso de xeque
    
    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        turno (str): "brancas" ou "pretas" (quem está em xeque)

    Return:
        str: texto com 3 linhas
    """
    posicao_rei = achar_rei(tabuleiro, turno) #localiza o rei que está em xeque
    atacantes = quem_ataca(tabuleiro, posicao_rei, trocar_turno(turno)) #localiza as peças que atacam o rei
    textos = []
    for atacante in atacantes:
        textos.append(descrever_casa(tabuleiro, atacante))
    linha1 = "*** XEQUE! O rei das " + turno + " (" + descrever_casa(tabuleiro, posicao_rei) + ") está sendo atacado. ***"
    linha2 = "Quem ataca: " + ", ".join(textos)
    linha3 = "Você precisa tirar o rei do xeque."
    return linha1 + "\n" + linha2 + "\n" + linha3

def avisar_estado(tabuleiro: list, turno: str) -> str:
    """
    Avisa o jogador se o seu rei está em xeque  ou se a partida acabou

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        turno (str): "brancas" ou "pretas"

    Return:
        str: o estado (veja estado_da_partida)
    """
    estado = estado_da_partida(tabuleiro, turno)
    vencedor = trocar_turno(turno)

    if estado == "xeque-mate":
        print()
        print("#" * 50)
        print(" XEQUE-MATE! O rei das " + turno + " não tem como escapar.")
        print(" VITÓRIA DAS " + vencedor.upper() + "!")
        print("#" * 50)
    elif estado == "afogamento":
        print()
        print("#" * 50)
        print(" EMPATE por afogamento: as " + turno + " não estão em xeque,")
        print(" mas não têm nenhuma jogada permitida.")
        print("#" * 50)
    elif estado == "xeque":
        print()
        print(texto_do_xeque(tabuleiro, turno))
    return estado

def mostrar_opcoes(tabuleiro: list, turno: str, origem: tuple) -> list:
    """
    Mostra o tabuleiro destacando as casas para onde a peça escolhida pode ir

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        turno (str): "brancas" ou "pretas"
        origem (tupla): linha e coluna da peça escolhida

    Return:
        list: casas permitidas
    """
    peca = tabuleiro[origem[0]][origem[1]]
    casa = posicao_para_texto(origem) #transforma a posição da peça em letra e número
    if peca == " ":
        print("Não existe peça em " + casa + ".")
        return []
    if not controlar_turno(tabuleiro, origem, turno):
        print("A peça em " + casa + " não é das " + turno + ".")
        return []

    nome = descrever_casa(tabuleiro, origem)
    destinos = casas_da_peca(tabuleiro, turno, origem) #recebe onde a peça pode ir
    if len(destinos) == 0:
        print(nome + " não tem para onde ir agora.")
        return destinos

    mostrar_tabuleiro(tabuleiro, destinos)
    print("Peça escolhida: " + nome)
    print("●● = casa livre permitida    * = captura permitida")
    print("Casas permitidas: " + lista_de_casas(tabuleiro, destinos))
    return destinos

def pedir_destino(tabuleiro: list, turno: str, origem: tuple) -> tuple:
    """
    Depois que o jogador escolhe a peça, mostra as casas permitidas e pede o destino.

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        turno (str): "brancas" ou "pretas"
        origem (tupla): linha e coluna da peça escolhida

    Return:
        tupla (linha, coluna) do destino ou None
    """
    destinos = mostrar_opcoes(tabuleiro, turno, origem) #mostra as casas permitidas
    if len(destinos) == 0:
        return None

    while True:
        resposta = limpar_texto(input("Para qual casa? (ex: " + posicao_para_texto(destinos[0]) + ") ou 'voltar': "))
        if resposta.lower() == "voltar":
            return None
        destino = texto_para_posicao(resposta)
        if destino is None:
            print("Casa não entendida. Digite letra + número, ex: " + posicao_para_texto(destinos[0]))
        elif destino in destinos:
            return destino
        else:
            print("Essa casa não é permitida. Escolha uma destas: " + lista_de_casas(tabuleiro, destinos))

def jogar() -> None:
    """
    Partida entre dois jogadores

    Parâmetros:
        sem parâmetros

    Return:
        None
    """
    tabuleiro = criar_tabuleiro()
    turno = "brancas"

    while True:
        print()
        mostrar_tabuleiro(tabuleiro)
        estado = avisar_estado(tabuleiro, turno)
        if estado == "xeque-mate" or estado == "afogamento":
            print("Fim de jogo.")
            return
            
        #recebe a jogada ou a casa da peça que o jogador quer mover
        entrada = input("\nVez das " + turno + ". Digite a peça (ex: e2) para ver as casas permitidas,"
                        + " a jogada (ex: e2 e4) ou 'sair': ")
        #limpa a mensagem da entrada para ficar somente letra + número
        limpo = entrada.lower().replace(' ', '').replace('-', '').replace(',', '')
        if limpo == "sair":
            print("Partida encerrada.")
            return
        #analisa se a mensagem veio certa
        if len(limpo) == 2:
            origem = texto_para_posicao(limpo)
            if origem is None:
                print("Casa não entendida. Digite letra + número, ex: e2")
                continue
            destino = pedir_destino(tabuleiro, turno, origem)
            if destino is None:
                continue
            jogada = (origem, destino)
        else: #recebe a jogada
            jogada = ler_jogada(entrada)
            if jogada is None:
                print("Jogada não entendida. Digite a peça (ex: e2) ou a jogada inteira (ex: e2 e4)")
                continue
        #executa a jogada
        sucesso, mensagem, capturada, turno_seguinte = executar_jogada(tabuleiro, turno, jogada[0], jogada[1])
        if not sucesso:
            print("Jogada inválida: " + mensagem)
            continue
        if capturada is not None:
            print("Captura! Peça capturada: " + nome_da_peca(capturada) + " " + capturada)
        turno = turno_seguinte

def main() -> None:
    """
    Inicia o jogo de xadrez

    Parâmetros:
        sem parâmetros

    Return:
        None
    """
    print("=" * 11, "JOGO DE XADREZ", "=" * 11)
    print(" ")
   
    jogar() #começa o jogo

if __name__ == "__main__":
    main()
