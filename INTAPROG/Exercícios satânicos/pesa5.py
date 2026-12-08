'''Uma escola está organizando um campeonato de palavras entre equipes de estudantes. 
Durante o campeonato, cada equipe deverá apresentar uma sequência de palavras. Cada palavra receberá uma pontuação de acordo com as seguintes regras:
- Cada vogal vale 2 pontos;
- Cada consoante vale 1 ponto.
A pontuação de uma palavra é dada pela soma dos pontos de todas as suas letras.

As palavras apresentadas pelas equipes são armazenadas em uma lista de listas, em que cada lista interna contém as palavras apresentadas por uma determinada equipe. 
As equipes não necessariamente apresentam a mesma quantidade de palavras.

Por exemplo, considere as palavras apresentadas por três equipes:

Equipe 1: casa computador sol
Equipe 2: python lua
Equipe 3: programacao gato bola ovo

Cálculo da pontuação das palavras

Equipe 1: 6 14 4
Equipe 2: 6 5
Equipe 3: 16 6 6 5

Em anexo a essa questão há um arquivo chamado campeonato.py. Baixe este arquivo e o complete com o que se pede abaixo:

1 – Escreva uma FUNÇÃO em Python chamada calcula_pontuacao que recebe como parâmetro uma string representando uma palavra. 
A função deverá calcular e retornar a pontuação da palavra, considerando as regras de pontuação descritas anteriormente.

2 – Escreva uma FUNÇÃO em Python chamada pontua_equipes que recebe como parâmetro uma lista de listas contendo as palavras apresentadas pelas equipes.

Essa função deverá utilizar obrigatoriamente a função calcula_pontuacao para calcular a pontuação de cada palavra e retornar uma 
nova lista de listas contendo as respectivas pontuações.

A lista retornada deverá possuir a mesma quantidade de listas internas e de elementos em cada lista interna que a lista original, 
respeitando a ordem das equipes e das palavras apresentadas.

3 – Escreva uma FUNÇÃO em Python chamada analisa_resultados que recebe como parâmetro a lista de listas retornada pela função pontua_equipes e imprime:
- A pontuação total de cada equipe;
- A quantidade total de palavras que receberam pontuação maior ou igual a 10 pontos;
- O número da equipe vencedora, ou seja, aquela que obteve a maior pontuação total.
Em caso de empate, deverá ser considerada vencedora a equipe que aparece primeiro na lista.
Regras
- É OBRIGATÓRIA a utilização de listas e listas de listas e seus respectivos conceitos.
- É OBRIGATÓRIA a utilização do comando for para percorrer as listas e as strings.
- A lista original não deverá ser modificada.
- Considere que todas as palavras são compostas exclusivamente por letras minúsculas, sem acentos.
- Considere como vogais apenas as letras a, e, i, o e u.
- NÃO É PERMITIDA a utilização de métodos não vistos na disciplina.

Entrada
A primeira linha contém um número inteiro N, representando a quantidade de equipes participantes do campeonato. 
Para cada equipe, será fornecido um número inteiro M, representando a quantidade de palavras apresentadas pela equipe, 
seguido de M linhas contendo as respectivas palavras. Considere que existe pelo menos uma equipe e que cada equipe apresenta pelo menos uma palavra.

Saída
A saída deverá apresentar a pontuação total de cada equipe, a quantidade de palavras que receberam pontuação maior ou 
igual a 10 pontos e o número da equipe vencedora, conforme os exemplos de execução.'''


def main():
    N = int(input())
    equipes = []
    for i in range(N):
        M = int(input())
        palavras = []
        for j in range(M):
            palavras.append(input())
        equipes.append(palavras)
    pontuacoes = pontua_equipes(equipes)
    analisa_resultados(pontuacoes)

def pontua_equipes(A):
    B = []
    for i in range(len(A)):
        P = []
        for j in range(len(A[i])):
            pt = calcula_pontuacao(A[i][j])
            P.append(pt)
        B.append(P)
    return B

def calcula_pontuacao(p):
    pont = 0
    for i in range(len(p)):
        if p[i] == 'a' or p[i] == 'e' or p[i] == 'i' or p[i] == 'o' or p[i] == 'u':
            pont += 2
        else:
            pont += 1
    return pont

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
        print(f'Equipe {i + 1}: {t}')
        if t > ma:
            ma = t
            e = i+1
    print(f'Palavras com 10 pontos ou mais: {c}')
    print(f'Equipe vencedora: {e}')

if __name__ == "__main__":
    main()
