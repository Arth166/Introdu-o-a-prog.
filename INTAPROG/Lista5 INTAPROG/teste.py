def main():
    A = []
    cria(A)
    q = veri(A)
    print(A)
    print(q)    
def cria(A):
    e = int(input())
    while e != -1:
        A.append(e)
        e = int(input()) 
def veri(A):
    q = 0
    for i in range(len(A)):
        q += 1
    return q
main()