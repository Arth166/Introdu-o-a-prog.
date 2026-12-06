'''Leia uma lista de 16 posições e troque os 8 primeiros valores pelos 8 últimos e vice-e-versa. Escreva ao
final a lista obtida.'''

def main():
    A = []
    cria(A)
    troca(A)
    print(A)
def cria(A):
    for i in range(16):
        e = int(input())
        A.append(e)
def troca(A):
    a = 0
    for i in range(16):
        if i < 8:
            a = A[i]
            A[i] = A[i + 8]
            A[i+8] = a
main()