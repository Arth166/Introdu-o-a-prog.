def cria(A):
    for i in range(10):
        a = int(input())
        A.append(a)
    return A
def posm10(A):
    for i in range(len(A)):
        if A[i] < 10:
            print(i,A[i])
def main():
    A = []
    A = cria(A)
    posm10(A)
main()


    