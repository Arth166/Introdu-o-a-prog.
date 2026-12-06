'''Faça um algoritmo que leia um conjunto de 30 valores. Para cada valor lido, coloque em uma lista P ou I,
conforme os valores forem pares ou ímpares. O tamanho das listas P e I é de 10 posições. Cada vez que
encher uma das listas, (P ou I) esvazie-o, mostrando os valores que estavam na lista. Cada lista P ou I
pode ser preenchido quantas vezes forem necessárias. No final, mostre os valores que restaram em cada
uma das listas.'''

def main():
    P = []
    I = []
    for i in range(30):
        e = int(input())
        if e%2 == 0:
            P.append(e)
        else:
            I.append(e)
        if len(P) > 10:
            execucao(P)
        if len(I) > 10:
            execucao(I)

    print(f'Lista par: {P}\nLista impar: {I}')

def execucao(A):
    print(A)
    A.clear()

def cabe(A):
    if len(A) <= 10:
        return True
    else:
        return False

main()