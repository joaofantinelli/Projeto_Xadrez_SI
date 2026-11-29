# módulo adicionado, não estava no escopo inicial (Luana)
# guarda as funções que verificam se uma jogada pode acontecer
from tabuleiro import posicao_valida, mover_peca
from tabuleiro import peoes, torres, cavalos, bispos, damas, reis
from pecas_linha import movimento_torre, movimento_bispo, movimento_dama, caminho_livre
from capturas import movimento_rei, movimento_cavalo, mesma_cor, capturar_peca, captura_permitida
from peao import movimento_peao, promocao_peao, controlar_turno, trocar_turno
from xeque import copiar_tabuleiro, rei_em_xeque

def trajeto_da_peca_possivel(peca: str, origem: tuple, destino: tuple) -> bool:
    """
    Diz se o desenho do trajeto combina com a peça

    Parâmetros:
        peca (str): torre, bispo ou dama
        origem: linha e coluna da peça escolhida
        destino (tupla): linha e coluna do destino

    Return:
        bool
    """
    #calcula a diferença entre a linha e a coluna de origem e destino
    dif_linha = destino[0] - origem[0]
    dif_coluna = destino[1] - origem[1]
    parou = (dif_linha == 0 and dif_coluna == 0)
    reta = (dif_linha == 0 or dif_coluna == 0) and not parou
    diagonal = (abs(dif_linha) == abs(dif_coluna)) and not parou
    if peca in torres:
        return reta
    if peca in bispos:
        return diagonal
    return reta or diagonal #dama

def validar_movimento(tabuleiro: list, origem: tuple, destino: tuple) -> tuple:
    """
    Escolhe a regra de movimento de acordo com a peça que está na origem

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        origem (tupla): linha e coluna da peça escolhida
        destino (tupla): linha e coluna do destino

    Return:
        tupla (bool, str): se o movimento é válido e o motivo da recusa
    """
    peca = tabuleiro[origem[0]][origem[1]] #guarda a peça que está na posição de origem

    if peca in torres or peca in bispos or peca in damas:
        if peca in torres:
            valido = movimento_torre(tabuleiro, origem, destino)
        elif peca in bispos:
            valido = movimento_bispo(tabuleiro, origem, destino)
        else:
            valido = movimento_dama(tabuleiro, origem, destino)
        if valido:
            return (True, "")
        if trajeto_da_peca_possivel(peca, origem, destino) and not caminho_livre(tabuleiro, origem, destino):
            return (False, "caminho obstruído: há outra peça no meio")
        return (False, "essa peça não anda desse jeito")

    if peca in cavalos:
        if movimento_cavalo(tabuleiro, origem, destino):
            return (True, "")
        return (False, "o cavalo só anda em L")

    if peca in reis:
        if movimento_rei(tabuleiro, origem, destino):
            return (True, "")
        return (False, "o rei só anda uma casa")

    if peca in peoes:
        if movimento_peao(tabuleiro, origem, destino):
            return (True, "")
        return (False, "movimento inválido para o peão")

    return (False, "peça desconhecida")

def validar_jogada(tabuleiro: list, turno: str, origem: tuple, destino: tuple) -> tuple:
    """
    Confere as regras de uma jogada, nesta ordem: limites do tabuleiro, peça na origem, 
    turno, captura da mesma cor, regra de movimento da peça e captura permitida

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        turno (str): "brancas" ou "pretas"
        origem (tupla): linha e coluna da peça escolhida
        destino (tupla): linha e coluna do destino

    Return:
        tupla (bool, str): se a jogada segue as regras e o motivo da recusa
    """
    # verifica se as duas posições estão dentro do tabuleiro
    if not posicao_valida(origem[0], origem[1]) or not posicao_valida(destino[0], destino[1]):
        return (False, "casa fora do tabuleiro")

    # guarda a peça que está na posição de origem
    peca = tabuleiro[origem[0]][origem[1]]
    if peca == " ":
        return (False, "não existe peça na casa de origem")

    if not controlar_turno(tabuleiro, origem, turno):
        return (False, "não é a vez dessa peça (jogam as " + turno + ")")

    alvo = tabuleiro[destino[0]][destino[1]]
    if mesma_cor(peca, alvo):
        return (False, "não pode capturar peça da mesma cor")

    valido, motivo = validar_movimento(tabuleiro, origem, destino)
    if not valido:
        return (False, motivo)

    if alvo != " " and not captura_permitida(tabuleiro, origem, destino):
        return (False, "captura não permitida (o rei não pode ser capturado)")

    return (True, "")

def casas_da_peca(tabuleiro: list, turno: str, origem: tuple) -> list:
    """
    Lista as casas para onde a peça escolhida pode ir pelas regras da peça

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        turno (str): "brancas" ou "pretas"
        origem (tupla): linha e coluna da peça escolhida

    Return:
        list: destinos (linha, coluna) que a peça alcança
    """
    # guarda as casas que a peça pode alcançar
    destinos = []
    for linha in range(8):
        for coluna in range(8):
            valido, _ = validar_jogada(tabuleiro, turno, origem, (linha, coluna))
            if valido:
                destinos.append((linha, coluna))
    return destinos

def jogada_legal(tabuleiro: list, turno: str, origem: tuple, destino: tuple) -> tuple:
    """
    Confere a jogada segue as regras da peça e se o rei de quem jogou não está em xeque

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        turno (str): "brancas" ou "pretas"
        origem (tupla): linha e coluna da peça escolhida
        destino (tupla): linha e coluna do destino

    Return:
        tupla (bool, str): se a jogada é legal e o motivo da recusa
    """
    valido, motivo = validar_jogada(tabuleiro, turno, origem, destino)
    if not valido:
        return (False, motivo)

    # cria uma cópia para testar a jogada sem alterar o tabuleiro original
    copia = copiar_tabuleiro(tabuleiro)
    mover_peca(copia, origem, destino)
    if rei_em_xeque(copia, turno):
        peca = tabuleiro[origem[0]][origem[1]]
        if peca in reis:
            return (False, "o rei não pode ir para uma casa atacada")
        if rei_em_xeque(tabuleiro, turno):
            return (False, "seu rei está em xeque e essa jogada não resolve")
        return (False, "essa jogada deixaria seu rei em xeque")
    return (True, "")

def executar_jogada(tabuleiro: list, turno: str, origem: tuple, destino: tuple) -> tuple:
    """
    Tenta fazer uma jogada completa, se tudo estiver certo atualiza o tabuleiro e passa a vez

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        turno (str): "brancas" ou "pretas"
        origem (tupla): linha e coluna da peça escolhida
        destino (tupla): linha e coluna do destino

    Return:
        tupla (sucesso, mensagem, peca_capturada, proximo_turno)
        peca_capturada é None quando não houve captura
    """
    #confere se todas as regras estão sendo seguidas
    valido, motivo = jogada_legal(tabuleiro, turno, origem, destino)
    if not valido:
        return (False, motivo, None, turno)

    peca = tabuleiro[origem[0]][origem[1]]
    alvo = tabuleiro[destino[0]][destino[1]]

    capturada = None
    if alvo != " ":
        if not capturar_peca(tabuleiro, origem, destino):
            return (False, "captura não permitida (o rei não pode ser capturado)", None, turno)
        capturada = alvo
    else:
        mover_peca(tabuleiro, origem, destino)

    if peca == peoes:
        promocao_peao(tabuleiro, destino)  #só faz algo se o peão chegou ao fim

    return (True, "jogada realizada", capturada, trocar_turno(turno))

def jogadas_legais(tabuleiro: list, turno: str, origem: tuple) -> list:
    """
    Lista as casas de destino para onde a peça que está em origem pode realmente ir

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        turno (str): "brancas" ou "pretas"
        origem (tupla): linha e coluna da peça

    Return:
        list: destinos (linha, coluna) permitidos
    """
    # guarda as casas que a peça pode alcançar
    destinos = []
    for linha in range(8):
        for coluna in range(8):
            valido, _ = jogada_legal(tabuleiro, turno, origem, (linha, coluna))
            if valido:
                destinos.append((linha, coluna))
    return destinos

def todas_jogadas_legais(tabuleiro: list, turno: str) -> list:
    """
    Lista todas as jogadas legais de quem está na vez

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        turno (str): "brancas" ou "pretas"

    Return:
        list: tuplas (origem, destino)
    """
    # guarda todas as jogadas permitidas
    jogadas = []
    for linha in range(8):
        for coluna in range(8):
            origem = (linha, coluna)
            for destino in jogadas_legais(tabuleiro, turno, origem):
                jogadas.append((origem, destino))
    return jogadas

def existe_jogada_legal(tabuleiro: list, turno: str) -> bool:
    """
    Verifica se quem está na vez tem alguma jogada legal

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        turno (str): "brancas" ou "pretas"

    Return:
        bool
    """
    for linha in range(8):
        for coluna in range(8):
            origem = (linha, coluna)
            if controlar_turno(tabuleiro, origem, turno):
                for l_destino in range(8):
                    for c_destino in range(8):
                        valido, _ = jogada_legal(tabuleiro, turno, origem, (l_destino, c_destino))
                        if valido:
                            return True
    return False

def estado_da_partida(tabuleiro: list, turno: str) -> str:
    """
    Descreve a situação de quem está na vez

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        turno (str): "brancas" ou "pretas"

    Return:
        str
    """
    # verifica se o rei está sendo atacado e se ainda existe alguma jogada
    em_xeque = rei_em_xeque(tabuleiro, turno)
    tem_jogada = existe_jogada_legal(tabuleiro, turno)
    if em_xeque and not tem_jogada:
        return "xeque-mate"
    if not em_xeque and not tem_jogada:
        return "afogamento"
    if em_xeque:
        return "xeque"
    return "normal"
