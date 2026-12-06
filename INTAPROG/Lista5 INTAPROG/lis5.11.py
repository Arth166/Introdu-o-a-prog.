'''Faça um algoritmo que leia 2 listas A[10] e B[10]. A seguir, crie uma lista C que seja a intersecção de A
com B e mostre esta lista C. Obs.: Intersecção é quando um valor estiver nas duas listas. Considere que
não há elementos duplicados em cada uma das listas.'''

def main():
    A = []
    B = []
    print('digite os valores de A:')
    lelist(A)
    print('digite os valores de B:')
    lelist(B)
    C = []
    verif(A,B,C)
    print(f'Lista com intersecções: {C}')
    
def verif(A,B,C):
    for i in range(len(A)):
        for j in range(len(B)):
            if A[i] == B[j]:
                C.append(A[i])
                break
def lelist(L):
    for i in range(10):
        e = int(input())
        L.append(e)
main()
