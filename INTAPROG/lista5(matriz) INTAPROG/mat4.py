'''Declarar uma matriz com 3 linhas e 4 colunas para armazenar valores do tipo inteiro. Pedir
para a pessoa informar os números e depois exibir os elementos que foram guardados nessa
matriz.'''

def main():
    ma = []
    for i in range(3):
        l = []
        for k in range(4):
            l.append(int(input()))
        ma.append(l)
    print(ma)
    impma(ma)
    imab(ma)

def imab(m):
    for i in range(len(m)):
        print(m[i])
def impma(m):
    for i in range(len(m)):
        print()
        for k in range(len(m[i])):
            print(m[i][k], end='  ')
main()