'''Faça um algoritmo que leia um lista numérico D[60]. A seguir, troque o 1o elemento com o 31o , o 2o com
o 32o , etc. Mostre no final a lista modificada.'''

def main():
    A = []
    cria(A)
    troca(A)
    print(A)

def cria(A):
    for i in range(60):
        e = int(input())
        A.append(e)
def troca(A):
    t = 0
    for i in range(len(A)):
            t = A[i]
            A[i] = A[i + 31]
            A[31 + i] = t
            
main()