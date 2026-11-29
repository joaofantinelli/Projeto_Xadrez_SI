#módulo adicionado, não estava no escopo inicial (Luana)
from tabuleiro import posicao_valida, peoes, torres, cavalos, bispos, damas, reis
from tabuleiro import pecas_pretas, pecas_brancas
from pecas_linha import movimento_torre, movimento_bispo, movimento_dama
from capturas import movimento_rei, movimento_cavalo
from peao import trocar_turno

def copiar_tabuleiro(tabuleiro: list) -> list:
    """
    Cria uma cópia do tabuleiro para verificar a jogada deixa o próprio rei em xeque

    Parâmetros:
        tabuleiro (list): matriz 8x8 do jogo

    Return:
        list: cópia do tabuleiro original
    """
    copia = [] #cria uma nova matriz para não alterar o tabuleiro original
    for linha in tabuleiro:
        copia.append(linha[:]) #copia a linha inteira
    return copia

def cor_da_peca(peca: str) -> str:
    """
    Diz de que cor é a peça

    Parâmetros:
        peca (str): desenho da peça ou casa vazia

    Return:
        str: "brancas", "pretas" ou None (casa vazia)
    """
    if peca in pecas_brancas:
        return "brancas"
    if peca in pecas_pretas:
        return "pretas"
    return None

def achar_rei(tabuleiro: list, cor: str) -> tuple:
    """
    Procura o rei de uma cor no tabuleiro

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        cor (str): "brancas" ou "pretas"

    Return:
        tupla (linha, coluna) do rei ou None (se não existir)
    """
    # procura o rei em todas as casas do tabuleiro
    for linha in range(8):
        for coluna in range(8):
            peca = tabuleiro[linha][coluna]
            if peca in reis and cor_da_peca(peca) == cor:
                return (linha, coluna)
    return None

def peca_ataca_casa(tabuleiro: list, origem: tuple, casa: tuple) -> bool:
    """
    Verifica se a peça que está em origem atacaria a casa
    
    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        origem (tupla): linha e coluna da peça que ataca
        casa (tupla): linha e coluna da casa atacada

    Return:
        bool
    """
    if origem == casa:
        return False
    peca = tabuleiro[origem[0]][origem[1]]
    dif_linha = casa[0] - origem[0]
    dif_coluna = casa[1] - origem[1]

    if peca == peoes[1]: #branco sobe: linha diminui
        return dif_linha == -1 and (dif_coluna == 1 or dif_coluna == -1)
    if peca == peoes[0]: #preto desce: linha aumenta
        return dif_linha == 1 and (dif_coluna == 1 or dif_coluna == -1)

    if peca in torres:
        return movimento_torre(tabuleiro, origem, casa)
    if peca in bispos:
        return movimento_bispo(tabuleiro, origem, casa)
    if peca in damas:
        return movimento_dama(tabuleiro, origem, casa)
    if peca in cavalos:
        return movimento_cavalo(tabuleiro, origem, casa)
    if peca in reis:
        return movimento_rei(tabuleiro, origem, casa)
    return False

def quem_ataca(tabuleiro: list, casa: tuple, cor_atacante: str) -> list:
    """
    Lista todas as peças de uma cor que atacam uma casa

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        casa (tupla): linha e coluna da casa
        cor_atacante (str): "brancas" ou "pretas"

    Return:
        list: posições (linha, coluna) das peças que atacam a casa
    """
    atacantes = []
    if not posicao_valida(casa[0], casa[1]):
        return atacantes
    for linha in range(8):
        for coluna in range(8):
            peca = tabuleiro[linha][coluna]
            if cor_da_peca(peca) == cor_atacante:
                if peca_ataca_casa(tabuleiro, (linha, coluna), casa):
                    atacantes.append((linha, coluna))
    return atacantes


def casa_atacada(tabuleiro: list, casa: tuple, cor_atacante: str) -> bool:
    """
    Verifica se uma casa está sendo atacada por alguma peça de uma cor

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        casa (tupla): linha e coluna da casa
        cor_atacante (str): "brancas" ou "pretas"

    Return:
        bool
    """
    return len(quem_ataca(tabuleiro, casa, cor_atacante)) > 0


def rei_em_xeque(tabuleiro: list, cor: str) -> bool:
    """
    Verifica se o rei de uma cor está em xeque

    Parâmetros:
        tabuleiro (lista): matriz 8x8 do jogo
        cor (str): "brancas" ou "pretas"

    Return:
        bool
    """
    posicao_rei = achar_rei(tabuleiro, cor)
    if posicao_rei is None:
        return False
    return casa_atacada(tabuleiro, posicao_rei, trocar_turno(cor))
