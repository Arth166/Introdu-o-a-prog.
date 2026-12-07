'''Uma empresa armazena, em uma lista de N posições, a quantidade de horas extras acumuladas por seus funcionários durante determinado período, ou seja, 
horas_extras[i] representa a quantidade de horas extras acumuladas pelo funcionário de índice i.

A empresa decidiu que, para cada 8 horas extras acumuladas, o funcionário terá direito a um dia completo de folga. As horas restantes 
que não completam um dia de folga deverão ser desconsideradas.

Em anexo à essa questão há um arquivo chamado q2.py. Baixe este arquivo e o complete com o que se pede abaixo:

a) Escreva uma FUNÇÃO em Python chamada calcula_folgas que recebe como parâmetro a lista de horas extras e retorna uma nova lista contendo, em cada posição, 
a quantidade de dias completos de folga a que cada funcionário tem direito.

b) Escreva uma FUNÇÃO em Python chamada analisa_folgas que recebe como parâmetro a lista retornada no item anterior e imprime:
A quantidade de funcionários que possuem entre 2 e 4 dias de folga, inclusive;

A média de dias de folga de todos os funcionários, com duas casas decimais.'''

def main():
    N = int(input())
    horas_extras = []
    for i in range(N):
        horas_extras.append(int(input()))
    folgas = calcula_folgas(horas_extras)

    print(folgas)

    analisa_folgas(folgas)

def calcula_folgas(h):
    l = []
    for i in range(len(h)):
        l.append(h[i] // 8)
    return l
def analisa_folgas(f):
    c = 0
    m1 = 0
    for i in range(len(f)):
        if f[i] >= 2 and f[i] < 5:
            c += 1
        m1 = m1 + f[i]
        m = m1/len(f)
    print(f'Funcionarios entre 2 e 4 folgas: {c}')
    print(f'Media de dias de folga: {m: .2f}')

if __name__ == "__main__":
    main()