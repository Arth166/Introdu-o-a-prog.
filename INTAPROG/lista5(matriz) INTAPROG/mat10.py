'''Ler uma matriz quadrada de ordem 3 com valores do tipo char e a seguir realizar a rotina de
busca para verificar se um dado elemento X está armazenado na matriz. Escrever a localização
(linha e coluna) se o elemento for encontrado na matriz ou a mensagem de “não encontrado”
caso contrário.'''

def main():
    ma = []
    for i in range(3):
        l = []
        for k in range(3):
            l.append(input())
        ma.append(l)
    veri(ma)

def veri(m):
    x = input('escolhe o valor: ')
    a = False
    for i in range(len(m)):
        for j in range(len(m[i])):
            if m[i][j] == x:
                print(f'x ta na coluna {j} e linha {i}')
                return
    print('sem x')
        
main()
