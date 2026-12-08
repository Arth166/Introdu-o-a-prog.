'''Um número inteiro pode ser representado de forma invertida, escrevendo seus dígitos na ordem contrária. 
Por exemplo, ao inverter o número 1234, obtemos 4321.

Entretanto, quando um número termina em zero, sua representação invertida deverá preservar os zeros à esquerda.
Por exemplo, ao inverter o número 1200, obtemos 0021.

Em anexo à essa questão há um arquivo chamado q4.py. Baixe este arquivo e o complete com o que se pede abaixo:

- Escreva uma FUNÇÃO em Python chamada inverte_numero, que recebe como parâmetro um número inteiro positivo e 
retorna uma string contendo todos os seus dígitos na ordem inversa.

Regras:
- É OBRIGATÓRIA a utilização do comando for como estrutura de repetição.
- É OBRIGATÓRIA a manipulação de strings para a construção do número invertido.
- Todos os dígitos deverão ser preservados, inclusive os zeros.
- NÃO É PERMITIDA a utilização de métodos não vistos na disciplina.
- NÃO É PERMITIDA a utilização do fatiamento de strings com passo negativo ([::-1]).

Entrada
A primeira linha contém um número inteiro N, indicando a quantidade de números que serão invertidos. 
Nas N linhas seguintes, são fornecidos os números inteiros positivos.

Saída
Para cada número informado, imprima sua representação invertida, preservando todos os seus dígitos.'''

def main():
    N = int(input())

    for i in range(N):
        numero = int(input())
        resultado = inverte_numero(numero)
        print(resultado)

def inverte_numero(n):
    n = str(n)
    t = ''
    for i in range(len(n)-1, -1, -1):
        t = t + n[i]
    return t

if __name__ == "__main__":
    main()