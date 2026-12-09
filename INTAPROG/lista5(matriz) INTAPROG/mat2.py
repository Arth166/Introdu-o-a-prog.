'''Declarar uma matriz quadrada de ordem 3, ou seja, 3 linhas por 3 colunas para armazenar
valores do tipo float. Pedir para a pessoa informar os valores e depois exibir os elementos que
foram guardados na matriz.'''

def main():
    ma = []
    for i in range(3):
        l=[]
        for k in range(3):
            l.append(float(input()))
        ma.append(l)
    implis(ma)

def implis(ma):
    for i in range(len(ma)):
        print()
        for k in range(len(ma[i])):
            print(ma[i][k], end='  ')
main()