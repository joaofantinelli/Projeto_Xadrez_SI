from tabuleiro import criar_tabuleiro, mostrar_tabuleiro, posicao_valida, mover_peca
from tabuleiro import peoes, torres, cavalos, bispos, damas, reis
from pecas_linha import movimento_torre, movimento_bispo, movimento_dama, caminho_livre
from capturas import movimento_rei, movimento_cavalo, mesma_cor, capturar_peca, captura_permitida
from peao import movimento_peao, promocao_peao, controlar_turno, trocar_turno

def texto_para_posicao(texto: str) -> tuple | None:
    """
    Converte a notação do tabuleiro (ex: a2) para a posição na matriz (ex: (6, 0))

    Parâmetros:
        texto (str): casa escrita como letra (a-h) + número (1-8)

    Return:
        tupla | None
    """
    if len(texto) != 2: #confere se o jogador digitou só 2 caracteres
        return None
    letras = 'abcdefgh' #colunas da esquerda para direita
    numeros = '12345678' #linhas de baixo para cima

    coluna = None 
    for i in range(8):
        if texto[0] == letras[i]: #acha o índice da coluna (0-7) na matriz
            coluna = i #a(0)|b(1)|c(2)|d(3)|e(4)|f(5)|g(6)|h(7)

    linha = None 
    for i in range(8):
        if texto[1] == numeros[i]: #converte 8-1 para o índice da linha 0-7 da matriz
            linha = 7 - i #8(0)|7(1)|6(2)|5(3)|4(4)|3(5)|2(6)|1(7)
    if coluna is None or linha is None: #caso seja inválido
        return None

    return (linha, coluna)

def movimento_valido_peca(tabuleiro: list, origem: tuple, destino: tuple) -> bool:
    """
    Verifica se a peça na origem pode ir até o destino
    
    Parâmetros:
        tabuleiro (lista): matriz 8x8 que guarda as peças e casas vazias
        origem (tupla): guarda a posição da linha e coluna da peça escolhida
        destino (tupla): guarda a posição da linha e coluna do destino da peça

    Return:
        bool
    """
    peca = tabuleiro[origem[0]][origem[1]] #identifica qual peça está na casa

    if peca in peoes:
        return movimento_peao(tabuleiro, origem, destino)
    if peca in torres:
        return movimento_torre(tabuleiro, origem, destino) and caminho_livre(tabuleiro, origem, destino)
    if peca in cavalos:
        return movimento_cavalo(tabuleiro, origem, destino)
    if peca in bispos:
        return movimento_bispo(tabuleiro, origem, destino) and caminho_livre(tabuleiro, origem, destino)
    if peca in damas:
        return movimento_dama(tabuleiro, origem, destino) and caminho_livre(tabuleiro, origem, destino)
    if peca in reis:
        return movimento_rei(tabuleiro, origem, destino)

    return False
    
def jogar() -> None:
    """
    Executa a partida entre os dois jogadores

    Parâmetros:
        sem parâmetros

    Return:
        None
    """
    tabuleiro = criar_tabuleiro() #tabuleiro inicial
    turno = 'brancas' #regra: sempre começa pelas brancas

    while True:
        print()
        mostrar_tabuleiro(tabuleiro) #tabuleiro atual

        #escolha da peça que será movida
        entrada_origem = input(f'\nVez das {turno}. Qual peça você quer escolher? (ex: a2) ou sair:').strip().lower()
        
        if entrada_origem == "sair": #encerra o jogo
            print('Partida encerrada.')
            break

        origem = texto_para_posicao(entrada_origem)
        if origem is None: #caso seja inválido 
            print('Casa não entendida. Digite letra + número, ex: a2')
            continue

        if not posicao_valida(origem[0], origem[1]): #checa limite
            print('Posição fora do tabuleiro.')
            continue

        peca_origem = tabuleiro[origem[0]][ origem[1]]
        if peca_origem == ' ': #casa vazia
            print('Não há peça nessa casa.')
            continue

        if not controlar_turno(tabuleiro, origem, turno): #confere se a peça é de quem está jogando
            print(f'Essa peça não é das {turno}.')
            continue

        #escolha da casa a onde a peça irá
        entrada_destino = input('Para qual lugar você quer levar ela? (ex: b4)').strip().lower()

        destino = texto_para_posicao(entrada_destino) 
        if destino is None: #caso seja inválido
            print('Destino inválido. Digite letra + número, ex: b4')
            continue

        if not posicao_valida(destino[0], destino[1]): #checa limite
            continue

        if origem == destino:
            print('Origem e destino não podem ser iguais.')
            continue

        peca_destino = tabuleiro[destino[0]][destino[1]]
        if peca_destino != ' ' and mesma_cor(peca_origem, peca_destino):
            print('Você não pode capturar uma peça da mesma cor.')
            continue

        if not movimento_valido_peca(tabuleiro, origem, destino):
            print('Movimento inválido para essa peça ou caminho bloqueado.')
            continue

        if peca_destino != ' ':
            capturar_peca(tabuleiro, origem, destino)
            print(f'Peça {peca_destino}  capturada!')
            
        else:
            mover_peca(tabuleiro, origem, destino)
       
        #verifica se o peão chegou na última fileira
        if peca_origem in peoes:
            promocao_peao(tabuleiro, destino)
            
        turno = trocar_turno(turno) #passa a vez para o outro jogador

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
