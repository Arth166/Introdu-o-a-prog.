'''Ler uma matriz quadrada de ordem 3 com valores inteiros gerados aleatoriamente pelo
programa. Use a faixa de valores de 0 a 9 para preencher a mesma. Mostre a matriz resultante
na tela.'''
import random

def main():
    ma = []
    bd = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    for i in range(3):
        l = []
        for j in range(3):
            l.append(random.choice(bd))
        ma.append(l)
    impma(ma)

def impma(m):
    for i in range(len(m)):
        print()
        for j in range(len(m[i])):
            print(m[i][j], end=' ')
main()