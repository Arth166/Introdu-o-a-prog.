'''Leia uma lista de 25 posições e em seguida um valor X qualquer. Seu programa deverá fazer uma busca
do valor de X na lista lido e informar a posição em que foi encontrada a primeira ocorrência ou se não foi
encontrado. Pensando na possibilidade de repetição, também deve ser retornada quantas ocorrências do
valor X foram identificadas.'''

def main():
    A = []
    criar(A)
    e = int(input('x? '))
    i, q = veri(A, e)
    imp(i, q)
def criar(A):
    for i in range(25):
        e = int(input())
        A.append(e)
def imp(i, q):
    if q == 1:
        print(f'Não tem repetição naum (ele ta em {i})')
    elif q == 0:
        print('isso dai nem existe meu')
    else: 
        print(f'A porra foi encontrada primeiro em {i} e foi vista {q} vezes')
def veri(A, e):
    q = 0
    ind = 0
    ac = False
    for i in range(len(A)):
        if e == A[i]:
            q += 1
            if not ac:
                ind = i
                ac = True
    return ind, q
main()