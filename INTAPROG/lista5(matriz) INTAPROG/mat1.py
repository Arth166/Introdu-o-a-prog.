''' Declarar e exibir os elementos de uma matriz quadrada de ordem 3, ou seja, 3 linhas por 3
colunas com valores inteiros pré-determinados (quando você declarar a matriz, será necessário
fornecer os valores).'''

def main():
    ma = []
    for i in range(3):
        l = []
        for j in range(3):
            l.append(int(input()))
        ma.append(l)
    print(ma)
    impma(ma)

def impma(m):
    for i in range(len(m)):
        print()
        for j in range(len(m[i])):
            print(m[i][j], end=' ')
main()
