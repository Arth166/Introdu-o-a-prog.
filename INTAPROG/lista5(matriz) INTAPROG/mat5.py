'''Ler uma matriz quadrada de ordem 3 com valores do tipo inteiro e a seguir contar quantos
elementos da matriz são iguais a zero e apresentar este resultado.'''

def main():
    ma = []
    for i in range(3):
        l = []
        for j in range(3):
            l.append(int(input()))
        ma.append(l)
    c = cont(ma)
    print(f'tem {c} zeros.')
    impli(ma)
def impli(m):
    for i in range(len(m)):
        print()
        for j in range(len(m[i])):
            print(m[i][j], end=' ')
def cont(m):
    c = 0
    for i in range(len(m)):
        for j in range(len(m[i])):
            if m[i][j] == 0:
                c += 1
    return c
main()