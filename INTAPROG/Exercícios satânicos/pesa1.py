"""Uma estação meteorológica registra uma sequência de temperaturas inteiras ao longo do dia. A equipe responsável deseja desenvolver um programa capaz de analisar o 
comportamento dessas temperaturas, identificando ocorrências de crescimento e decrescimento contínuo. Considere uma ocorrência de crescimento contínuo quando três 
temperaturas consecutivas estiverem em ordem estritamente crescente e uma ocorrência de decrescimento contínuo quando três temperaturas consecutivas estiverem em ordem 
estritamente decrescente. Para cada ocorrência identificada, deseja-se também calcular a amplitude da variação, dada pela diferença, em valor absoluto, entre a primeira e a 
terceira temperatura da ocorrência.

Escreva um programa em Python que leia uma sequência de temperaturas inteiras e armazene os valores em uma lista chamada temperaturas. 
A leitura deverá ser encerrada quando o valor -1 for informado.

Percorra a lista de temperaturas e determine a quantidade de ocorrências de crescimento contínuo e de decrescimento contínuo.

Para cada ocorrência identificada, calcule a amplitude da variação e armazene o resultado em uma nova lista chamada amplitudes, 
respeitando a ordem em que as ocorrências foram identificadas.

Ao final do processamento, imprima a quantidade de crescimentos contínuos, a quantidade de decrescimentos contínuos e a lista de amplitudes.

Regras:
- É OBRIGATÓRIA a utilização do comando for para percorrer a lista de temperaturas.
- O valor -1 não deverá ser armazenado na lista de temperaturas.
- Uma mesma temperatura poderá participar de mais de uma ocorrência.
- Temperaturas consecutivas iguais não caracterizam crescimento nem decrescimento.
- A lista original não deverá ser modificada durante o processamento.
- NÃO É PERMITIDA a utilização de métodos não vistos na disciplina."""

def main():
    T = []
    criat(T)
    te = T + []
    A, c, d = veri(T)
    print(f"Crescimentos: {c}")
    print(f'Decrescimentos: {d}')
    print(A)
        
def veri(A):
    c = 0
    d = 0
    a = []
    for i in range(len(A) - 2):
        if (A[i] < A[i+1] and A[i] < A[i+2]) and (A[i+1] < A[i+2]):
            a.append(A[i+2] - A[i])
            c += 1
        if (A[i] > A[i+1] and A[i] > A[i+2]) and (A[i+1] > A[i+2]):
            a.append(A[i] - A[i+2]) 
            d += 1
    return a, c, d
def criat(T):
    e = int(input())
    while e != -1:
        T.append(e)
        e = int(input())
main()