'''n = 'arquivo.exe'
N = ['oi.exe', 'tchau.pngexe', 'guloso.jpg']

for i in range(len(N)):
    t = ''
    for j in range(len(N[i])-1, -1, -1):
        if N[i][j] == '.':
            break
        else:
            t = t + N[i][j]
    t = t[::-1]
    print(t)
'''
'''n = 'gulosos.com'
t = ''
for i in range(len(n)-1, -1, -1):
    if n[i] == '.':
        break
    else:
        t = t + n[i]
print(t)
t = t[::-1]
print(t)
'''
'''def calcula_pontuacao(p):
    pont = 0
    for i in range(len(p)):
        if p[i] == 'a' or p[i] == 'e' or p[i] == 'i' or p[i] == 'o' or p[i] == 'u':
            pont += 2
        else:
            pont += 1
    return pont

def pontua_equipes(A):
    B = []
    for i in range(len(A)):
        P = []
        for j in range(len(A[i])):
            pt = calcula_pontuacao(A[i][j])
            P.append(pt)
        B.append(P)
    return B

def analisa_resultados(lp):
    c = 0
    ma = 0
    e = 0
    for i in range(len(lp)):
        t = 0
        for j in range(len(lp[i])):
            if lp[i][j] >= 10:
                c += 1 
            t = t + lp[i][j]
            if t > ma:
                ma = t
                e = i+1
        print(f'Equipe {i + 1}: {t}')
    print(f'Palavras com 10 pontos ou mais: {c}')
    print(f'Equipe vencedora: {e}')

p = [['casa', 'computador', 'v'], ['programacao', 'lua'], ['gato', 'bola', 'ovo'] ]
a = calcula_pontuacao(p)
b = pontua_equipes(p)
print(a)
print(b)

analisa_resultados(b)'''

B = [1, 2, 3, 4]

e = False
for i in range(len(B)-1, -1, -1):
    if i % 2 == 0:
        B.pop(i)
print(B)
