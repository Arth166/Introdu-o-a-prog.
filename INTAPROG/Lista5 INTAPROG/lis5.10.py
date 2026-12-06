'''Faça um algoritmo que leia um lista G[5] que contém a letra certa da resposta de uma prova que constou
de 5 questões objetivas. A seguir leia 15 nomes de alunos e de listas R[5], que seriam as respostas de
cada aluno para as questões, da letra A até a letra E, sendo que deve ser lido um nome de aluno e um
lista de respostas por vez. Para cada aluno, mostre o seu nome, número de acertos e a sua nota, sendo
que todas as questões têm o mesmo valor (2 pt).'''

def main():
    G = []
    R = []
    resp(G)
    n = input()
    i = 0
    while i < 5:
        ralun(R)
        imp(n, confere(R, G))
        n = input()
        i+=1

def resp(G):
    for i in range(5):
        e = input('Gaba? ')
        G.append(e)

def ralun(R):
    for i in range(5):
        e = input('resposta? ')
        R.append(e)
def confere(R, G):
    ac = 0
    for i in range(len(G)):
            if R[i] == G[i]:
                ac += 1
    return ac
def imp(n, ac):
    nt = ac * 2
    print(f'O aluno {n} tem {ac} acertos e sua nota foi {nt}.')
main()