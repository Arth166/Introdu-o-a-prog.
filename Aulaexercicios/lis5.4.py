def criar(N):
    for i in range(20):
        a = int(input())
        N.append(a)
def menor(N):
    men = N[0]
    ind = 0
    for i in range(len(N)):
        if N[i] < men:
            men = N[i]
            ind = i
    print(men, ind)
    return men
def main():
    N = []
    criar(N)
    menor(N)
main()