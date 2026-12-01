#MÓDULO INTEGRANTE 4: testes automatizados e qualidade
from tabuleiro import criar_tabuleiro, posicao_valida, mover_peca
from tabuleiro import peoes, torres, cavalos, bispos, damas, reis
from pecas_linha import movimento_torre, movimento_bispo, movimento_dama, caminho_livre
from capturas import movimento_rei, movimento_cavalo, mesma_cor, capturar_peca
from peao import movimento_peao, controlar_turno, trocar_turno


def testar_peao():
    """Testa movimentos válidos, captura e bloqueios do peão"""
    tabuleiro = criar_tabuleiro()
    
    #PEÃO BRANCO
    #pode avançar 1 casa ou 2 casas
    assert movimento_peao(tabuleiro, (6, 4), (5, 4)) is True
    assert movimento_peao(tabuleiro, (6, 4), (4, 4)) is True

    #não pode andar para trás
    assert movimento_peao(tabuleiro, (6, 4), (7, 4)) is False

    #não pode andar 2 casas se a casa da frente estiver ocupada
    tabuleiro[5][4] = peoes[0] #peça bloqueando
    assert movimento_peao(tabuleiro, (6, 4), (4, 4)) is False

    #pode capturar peça preta na diagonal
    tabuleiro_captura = [[' ' for _ in range(8)] for _ in range(8)]
    tabuleiro_captura[4][4] = peoes[1] #peão branco
    tabuleiro_captura[3][3] = peoes[0] #peão preto na diagonal
    assert movimento_peao(tabuleiro_captura, (4, 4), (3, 3)) is True

    #PEÃO PRETO
    #pode avançar 1 casa ou 2 casas
    assert movimento_peao(tabuleiro, (1, 3), (2, 3)) is True
    assert movimento_peao(tabuleiro, (1, 3), (3, 3)) is True

    #não pode andar para trás
    assert movimento_peao(tabuleiro, (1, 3), (0, 3)) is False

    #não pode andar 2 casas se a casa da frente estiver ocupada
    tabuleiro[2][3] = peoes[1] #peça bloqueando
    assert movimento_peao(tabuleiro, (1, 3), (3, 3)) is False

    #pode capturar peça branca na diagonal
    tabuleiro_captura = [[' ' for _ in range(8)] for _ in range(8)]
    tabuleiro_captura[3][3] = peoes[0] #peão preto
    tabuleiro_captura[4][2] = peoes[1] #peão branco na diagonal 
    assert movimento_peao(tabuleiro_captura, (3, 3), (4, 2)) is True

def testar_turnos():
    """Testa controle e troca de turnos entre brancas e pretas"""
    tabuleiro = criar_tabuleiro()

    #posição inicial: peão branco está na linha 6 e peão preto na linha 1
    assert controlar_turno(tabuleiro, (6, 0), 'brancas') is True
    assert controlar_turno(tabuleiro, (6, 0), 'pretas') is False
    assert controlar_turno(tabuleiro, (1, 0), 'pretas') is True
    assert controlar_turno(tabuleiro, (1, 0), 'brancas') is False

    assert trocar_turno('brancas') == 'pretas'
    assert trocar_turno('pretas') == 'brancas'


def testar_outras_pecas_e_obstrucao():
    """Testa movimentos das peças e verifica o caminho livre"""
    tabuleiro_livre = [[' ' for _ in range(8)] for _ in range(8)]

    #TORRE
    tabuleiro_livre[4][4] = torres[1]
    #anda em linha reta
    assert movimento_torre(tabuleiro_livre, (4, 4), (4, 7)) is True
    #não anda na diagonal
    assert movimento_torre(tabuleiro_livre, (4, 4), (5, 5)) is False
    #tem bloqueio no caminho
    tabuleiro_livre[4][6] = peoes[0] #peça bloqueando
    assert caminho_livre(tabuleiro_livre, (4, 4), (4, 7)) is False
    tabuleiro_livre[4][6] = '' 

    #CAVALO
    tabuleiro_livre[4][4] = cavalos[1]
    #anda em L
    assert movimento_cavalo(tabuleiro_livre, (4, 4), (6, 5)) is True
    #não anda em linha reta
    assert movimento_cavalo(tabuleiro_livre, (4, 4), (4, 5)) is False

    #BISPO
    tabuleiro_livre[4][4] = bispos[1]
    #anda na diagonal
    assert movimento_bispo(tabuleiro_livre, (4, 4), (6, 6)) is True
    #não anda reto
    assert movimento_bispo(tabuleiro_livre, (4, 4), (4, 6)) is False
    #tem bloqueio no caminho
    tabuleiro_livre[5][5] = peoes[0] #peça bloqueando
    assert caminho_livre(tabuleiro_livre, (4, 4), (6, 6)) is False
    tabuleiro_livre[5][5] = ' '

    #DAMA   
    tabuleiro_livre[4][4] = damas[1]
    #anda em linha reta 
    assert movimento_dama(tabuleiro_livre, (4, 4), (1, 4)) is True
    #anda na diagonal
    assert movimento_dama(tabuleiro_livre, (4, 4), (1, 7)) is True
    #tem bloqueio no caminho
    tabuleiro_livre[2][4] = peoes[0] #peça bloqueando
    assert caminho_livre(tabuleiro_livre, (4, 4), (1, 4)) is False
    tabuleiro_livre[2][4] = ' '
   
    #REI
    tabuleiro_livre[4][4] = reis[1]
    #anda em 1 casa em qualquer direção 
    assert movimento_rei(tabuleiro_livre, (4, 4), (5, 5)) is True
    #anda em 1 casa em qualquer direção 
    assert movimento_rei(tabuleiro_livre, (4, 4), (4, 3)) is True
    #não anda 2 casas em qualquer direção
    assert movimento_rei(tabuleiro_livre, (4, 4), (6, 4)) is False

def testar_movimentacao_e_capturas():
    """Testa movimentação simples, bloqueio de mesma cor e captura de peça adversária"""
    tabuleiro = criar_tabuleiro()
    
    #movimentação simples: peão branco de (6, 4) para (4, 4)
    assert mover_peca(tabuleiro, (6, 4), (4, 4)) is True
    assert tabuleiro[4][4] == peoes[1] #peão branco foi para o destino
    assert tabuleiro[6][4] == ' ' #casa de origem ficou vazia

    #posição inicial: torre preta (0, 0) e cavalo preto (0, 1)
    assert mesma_cor(tabuleiro[0][0], tabuleiro[0][1]) is True
    #posição inicial: torre preta (0, 0) e peao branco (6, 0)
    assert mesma_cor(tabuleiro[0][0], tabuleiro[6][0]) is False

    #captura de peça adversária
    tabuleiro_captura = [[' ' for _ in range(8)] for _ in range(8)]
    tabuleiro_captura[4][4] = torres[1] #torre branca
    tabuleiro_captura[4][7] = torres[0] #torre preta
    assert mesma_cor(tabuleiro_captura[4][4], tabuleiro_captura[4][7]) is False
    assert capturar_peca(tabuleiro_captura, (4, 4), (4, 7)) is True
    assert tabuleiro_captura[4][7] == torres[1]
    assert tabuleiro_captura[4][4] == ' '


def testar_limites():
    """Testa posições válidas e fora dos limites do tabuleiro 8x8"""
    assert posicao_valida(0, 0) is True
    assert posicao_valida(7, 7) is True
    assert posicao_valida(-1, 0) is False
    assert posicao_valida(8, 2) is False


def main():
    """Executa todos os testes do projeto"""
    testar_peao()
    testar_turnos()
    testar_outras_pecas_e_obstrucao()
    testar_movimentacao_e_capturas()
    testar_limites()
    print("Todos os testes passaram com sucesso!")


if __name__ == '__main__':
    main()
