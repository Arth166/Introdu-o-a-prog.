'''Faça um algoritmo que leia um lista G[13] que é o gabarito de um teste da loteria esportiva, contendo os
valores 1 quando for coluna 1, 0 quando for coluna do meio e 2 quando for coluna 2. Ler a seguir, para
10 apostadores, o número do cartão de cada apostador e um lista R[13] que seriam as respostas dos
apostadores. Para cada apostador, mostre o número de acertos.'''

def main():
    G = []
    print('bota o gaba aq beta:')
    lelist(G)
    for i in range(10):
        R = []
        print('Nº do cartão: ')
        cart = int(input())
        print('Resposta do boboca:')
        lelist(R)
        print(f'Nº do cartão: {cart}\nNúmero de acertos: {corrigir(G,R)}')

def lelist(A):
    for i in range(13):
        e = int(input())
        A.append(e)
def corrigir(G, R):
    ac = 0
    for i in range(len(G)):
        if G[i] == R[i]:
            ac += 1
    return ac
main()