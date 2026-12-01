# Projeto Integrador de Lógica de Programação: Sistema Completo de Xadrez em Python
#### Orientador: **Maurício Correia Lemes Neto**
**Objetivo:** Desenvolver um sistema completo de simulação de xadrez em Python, utilizando funções, matrizes, validação de regras, modularização e trabalho em equipe.

## O projeto implementa
> - Tabuleiro virtual 8x8;
> - Todas as peças do xadrez;
> - Validação de movimentos;
> - Verificação de obstrução;
> - Captura de peças;
> - Controle de turnos;
> - Testes automatizados;
> - Simulação de uma partida com múltiplos movimentos.

## Como jogar

### 1. Iniciando o jogo

Requisito: Python 3. Com a pasta `xadrez/` aberta no terminal, execute o arquivo:
```
main.py
```
O tabuleiro será apresentado no terminal, com as peças organizadas em suas posições iniciais.

### 2. Escolhendo uma peça

A partida começa com as peças brancas. O jogo informará de qual jogador é a vez e solicitará a posição da peça que deseja movimentar.

Digite a coordenada da casa utilizando uma letra (de `a` até `h`) e um número (de `1` até `8`).

**Exemplo:** `a2`

### 3. Escolhendo o destino

Após selecionar a peça, informe a coordenada da casa para onde deseja movimentá-la.

**Exemplo:** `b4`

O movimento será validado de acordo com as regras da peça escolhida. Caso seja inválido, o jogo apresentará uma mensagem de aviso e permitirá uma nova tentativa.

### 4. Regras e funcionamento
> - As peças brancas começam a partida e jogam primeiro.
> - Os jogadores alternam os turnos após cada movimento válido.
> - Não é permitido movimentar uma peça pertencente ao adversário.
> - Não é permitido capturar peças da mesma cor.
> - Os movimentos devem respeitar as regras específicas de cada peça.
> - As peças não podem atravessar outras quando o movimento não permite esse tipo de deslocamento.
> - O peão pode ser promovido ao alcançar a última fileira do tabuleiro.

### 5. Encerrando a partida

Para encerrar o jogo a qualquer momento, digite `sair` quando o sistema solicitar a escolha da peça que deseja movimentar.

## Estrutura
```
xadrez/
│
├── main.py  ← Arquivo principal de execução
├── tabuleiro.py ← Estrutura e gerenciamento do tabuleiro
├── pecas_linha.py ← Movimento da T, B e D e verificação do caminho livre
├── capturas.py ← Movimento do R e C e funções de captura
├── peao.py ← Movimento do P e controle de turnos
├── testes.py ← Testes automatizados
├── README.md ← Descrição e instruções de utilização do projeto
└── relatorio.pdf ← Relatório técnico do projeto
```

## Integrantes e módulos

### Integrante 1 – Estrutura do Jogo e Tabuleiro: 
**@joaofantinelli**

**Responsabilidades:** Criar toda a infraestrutura do sistema.

**Funções:**
- `criar_tabuleiro()`
- `mostrar_tabuleiro()`
- `posicao_valida()`
- `mover_peca()`

**Funcionalidades obrigatórias:**
- Criar o tabuleiro 8x8.
- Posicionar todas as peças nas posições iniciais.
- Exibir o tabuleiro de forma organizada.
- Verificar se uma posição está dentro dos limites.
- Atualizar o tabuleiro após os movimentos.

**Entregáveis:** `tabuleiro.py`

### Integrante 2 – Peças de Movimento Linear: 
**@DaniloDona**

**Responsabilidades:** Implementar peças que se movem por várias casas.

**Peças:**
- Torre
- Bispo
- Dama

**Funções:**
- `movimento_torre()`
- `movimento_bispo()`
- `movimento_dama()`

**Funcionalidade obrigatória:** Implementar `caminho_livre()`, que deve impedir que:
- A torre atravesse peças.
- O bispo atravesse peças.
- A dama atravesse peças.

**Entregáveis:** `pecas_linha.py`

### Integrante 3 – Peças Especiais e Sistema de Capturas: 
**@antonioaparecidovitaljr**

**Responsabilidades:** Implementar as peças com lógica diferenciada.

**Peças:**
- Rei
- Cavalo

**Funções:**
- `movimento_rei()`
- `movimento_cavalo()`

**Sistema de capturas:**
- `mesma_cor()`
- `captura_permitida()`
- `capturar_peca()`

**Regras obrigatórias:**
- Impedir captura de peças da mesma cor.
- Permitir captura apenas de peças adversárias.
- Atualizar corretamente o tabuleiro após a captura.

**Entregáveis:** `capturas.py`

### Integrante 4 – Peão, Controle de Turnos e Qualidade: 
**@luanacarolinaf**

**Responsabilidades:** Implementar as regras do peão e garantir o funcionamento geral do sistema.

**Funções:**
- `movimento_peao()`
- `controlar_turno()`
- `trocar_turno()`

**Regras obrigatórias do peão:**
- Avançar uma casa.
- Avançar duas casas na primeira jogada.
- Capturar na diagonal.
- Não andar para trás.

**Sistema de turnos:** Brancas jogam, Pretas jogam, Brancas jogam...

**Testes automatizados:** criar testes para:
- Todas as peças.
- Capturas.
- Obstruções.
- Turnos.
- Movimentos inválidos.

**Documentação:**
- `README.md`
- Relatório do Projeto

**Entregáveis:** `peao.py`, `testes.py`, `README.md`

## Limitações
O jogo apresenta algumas limitações em relação às regras oficiais do xadrez, pois seu desenvolvimento teve como foco a implementação das movimentações básicas das peças e o funcionamento de uma partida entre dois jogadores.

Entre as funcionalidades não implementadas, estão:
> - Xeque e xeque-mate: o sistema não identifica quando o rei está sob ameaça nem verifica situações de xeque-mate.
> - Roque: não foi implementado o movimento especial que permite movimentar o rei e a torre simultaneamente.
> - En passant: a captura especial de peões não está disponível.
> - Empate: o sistema não identifica situações de empate, como afogamento ou repetição de posições.
> - Detecção do fim da partida: não há identificação automática de vitória ou derrota. A partida pode ser encerrada manualmente pelo jogador utilizando o comando sair.
