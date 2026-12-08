'''Imagine um baralho composto por N cartas, numeradas de 1 a N, dispostas em uma pilha de forma que a carta de 
número 1 esteja no topo e a carta de número N esteja na base.

Um jogador decidiu realizar uma brincadeira com esse baralho. Enquanto houver mais de uma carta na pilha, 
ele deverá realizar as seguintes operações, nesta ordem:
- Retirar a carta que está no topo do baralho e descartá-la;
- Retirar a próxima carta que está no topo do baralho e colocá-la na base do baralho.
Esse processo deverá ser repetido até que reste apenas uma carta no baralho.

Escreva um programa em Python que, dada a quantidade inicial de cartas do baralho, simule a 
brincadeira descrita e determine a ordem em que as cartas foram descartadas e qual foi a última carta restante no baralho.

Seu programa deverá armazenar as cartas do baralho em uma lista e, à medida que as cartas forem descartadas, 
armazená-las em uma segunda lista, respeitando a ordem em que foram descartadas.

Regras:
- É OBRIGATÓRIA a utilização de listas e seus respectivos conceitos para a resolução desta questão.
- É OBRIGATÓRIA a utilização de uma lista para representar o baralho e de outra lista para armazenar as cartas descartadas.
- O programa deverá simular todas as etapas do processo descrito no enunciado.
- NÃO É PERMITIDA a utilização de métodos, estruturas de dados ou bibliotecas não vistos na disciplina.
- O aluno deverá implementar o programa COMPLETO, incluindo a leitura dos dados, o processamento e a impressão dos resultados.

Entrada
A entrada consiste em um número inteiro N (1 ≤ N ≤ 1000), representando a quantidade inicial de cartas do baralho.

Saída
O programa deverá imprimir duas linhas. A primeira deverá conter a lista de cartas descartadas, na ordem em que foram descartadas. 
A segunda deverá conter o número da última carta restante no baralho.
Caso o baralho possua inicialmente apenas uma carta, a lista de cartas descartadas deverá ser vazia.'''

def main():
    n = int(input())
    B = []
    crial(B, n)
    D = org(B)
    print(B)
    print(f'Cartas descartadas: {D}')
    print(f'Carta restante: {B}')

def org(B):
    D = []
    while len(B) > 1:
        D.append(B.pop(0))
        e = B.pop(0)
        B.append(e)
    return D
def crial(N, n):
    for i in range(1000):
        N.append(i+1)
        if i == n-1:
            break
main()