'''Leia uma lista de 10 posições e verifique se existem valores iguais e os escreva.'''

def main():
    A = []
    cria(A)
    veri(A)

def cria(A):
    for i in range(10):
        e = int(input())
        A.append(e)
def veri(A):
    for i in range(len(A)):
        repete =False
        for j in range(i+1, len(A)):
            if A[i] == A[j]:
                repete = True
        if repete:
            primeira = True
            for k in range(i):
                if A[k] == A[i]:
                    primeira = False
        if primeira:
            print(A[i])
main()