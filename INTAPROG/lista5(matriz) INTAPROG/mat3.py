'''Declarar uma matriz quadrada de ordem 2, ou seja, 2 linhas por 2 colunas para armazenar
valores do tipo char. Pedir para a pessoa informar os caracteres e depois exibir os elementos
que foram guardados nessa matriz.'''

def main():
    ma = []
    for i in range(2):
        l = []
        for k in range(2):
            l.append(input())
        ma.append(l)
    impma(ma)
def impma(m):
    for i in range(len(m)):
        print()
        for j in range(len(m[i])):
            print(m[i][j], end='  ')
main()