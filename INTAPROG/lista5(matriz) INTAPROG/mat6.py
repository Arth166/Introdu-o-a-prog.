'''Ler uma matriz quadrada de ordem 3 com valores do tipo inteiro e a seguir contar quantos
elementos da matriz são pares e apresentar este resultado.'''

def main():
    ma = []
    for i in range(3):
        l = []
        for k in range(3):
            l.append(int(input()))
        ma.append(l)
    p = vpar(ma)
    print(p)

def vpar(m):
    c = 0
    for i in range(len(m)):
        for j in range(len(m[i])):
            if m[i][j] % 2 == 0:
                c += 1
    return c
main()