'''Uma empresa deseja desenvolver um sistema de segurança capaz de identificar arquivos potencialmente perigosos recebidos por seus funcionários. 
Para isso, o sistema deverá analisar a extensão de cada arquivo recebido.

Escreva um programa em Python que deverá ter, no mínimo, a função main e uma FUNÇÃO chamada verifica_arquivo que recebe como parâmetro uma string representando 
o nome completo de um arquivo, incluindo sua extensão (por exemplo, programa.exe).

Para este problema, considere que somente os arquivos cuja extensão seja exatamente exe são classificados como perigosos. Ao final do processamento, 
sua função deverá imprimir uma das seguintes mensagens:
Arquivo perigoso, caso a extensão seja exe;
Arquivo seguro, caso contrário.

Regras:
- É OBRIGATÓRIA a utilização do comando for como estrutura de repetição na função.
- A função não deverá modificar a string original.
- Considere que todos os nomes de arquivos possuem exatamente um ponto, separando o nome do arquivo de sua extensão.
- A comparação deverá diferenciar letras maiúsculas de minúsculas. Portanto, extensões como EXE e Exe não serão consideradas perigosas.
- NÃO É PERMITIDA a utilização de métodos não vistos na disciplina.

Formato da entrada:
A entrada consiste em uma sequência de strings, uma por linha, representando os nomes completos dos arquivos a serem analisados.
A leitura será encerrada quando a string STOP for informada. Essa string não representa um arquivo e, portanto, não deverá ser analisada.

Formato da saída:
Para cada arquivo analisado, deverá ser impressa uma linha contendo a mensagem correspondente à sua classificação, respeitando a ordem de entrada dos arquivos.'''

def main():
    A = []
    a = input('')
    while a != 'STOP':
        A.append(a)
        a = input('')
    print(A)
    for i in range(len(A)):
        verifica_arquivo(A[i])

def verifica_arquivo(A):
    t = ''
    for j in range(len(A)-1, -1, -1):
        if A[j] == '.':
            break
        else:
            t = t + A[j]
    t = t[::-1]
    if t == 'exe':
        print('Arquivo perigoso')
    else:
        print('Arquivo seguro')


'''def verifica_arquivo(A):
    t = ''
    dp = False
    for j in range(len(A)):
        if A[j] == '.':
            dp = True                
        if dp == True:
            t = t + A[j]
    if t == '.exe':
        print('Arquivo perigoso')
    else:
        print('Arquivo seguro')
'''
main()
