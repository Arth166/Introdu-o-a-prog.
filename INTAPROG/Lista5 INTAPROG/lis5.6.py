'''Faça um algoritmo que efetua a leitura de cinco elementos para uma lista A. No final, apresentar a soma
de todos os elementos que sejam ímpares, bem como a soma de todos os elementos que sejam pares.'''

"""
def cria(A):
    for i in range(5):
        e = int(input())
        A.append(e)
def vimp(A):
    I = 0
    for i in range(len(A)):
        if A[i] % 2 != 0:
            I = I + A[i]
    return I
def vpar(A):
    P = 0
    for i in range(len(A)):
        if A[i] % 2 == 0:
            P = P + A[i]
    return P
def main():
    A = []
    cria(A)
    P = vpar(A)
    I = vimp(A)
    print(f'Soma pares: {P}\nSoma impares: {I}')"""


def cria(A):
    for i in range(5):
        e = int(input())
        A.append(e)
def verif(A):
    I = 0
    P = 0
    for i in range(len(A)):
        if A[i] % 2 != 0:
            I = I + A[i]
        else:
            P = P + A[i]
    return P, I
def main():
    A = []
    cria(A)
    P, I = verif(A)
    print(f'Soma pares: {P}\nSoma impares: {I}')
main()
