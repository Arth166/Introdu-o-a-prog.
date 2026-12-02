#Exercicio da lista 5(ex1):
def criar(V):
    for i in range(6):
        a = int(input())
        V.append(a)
    return V
def neg(L):
    n = 0
    for i in range(len(L)):
        if L[i] < 0:
            n += 1
    return n

def main():
    V = []
    criar(V)
    q = neg(V)
    print(q)

main()
