'''Faça um algoritmo que leia um lista V[10] e um lista X[10]. A seguir, crie um lista Y[20] que conterá os
valores dos listas V e X em ordem crescente.'''

def main():
    V = []
    X = []
    crial(V)
    crial(X)
    Y = V + X
    ordenar(Y)
    print(Y)

def crial(A):
    for i in range(10):
        e = int(input())
        A.append(e)

def ordenar(Y):
    t = 0
    for i in range(len(Y)):
        for j in range(len(Y) - 1):
            if Y[j] > Y[j + 1]:
                t = Y[j]
                Y[j] = Y[j+1]
                Y[j+1] = t
main()