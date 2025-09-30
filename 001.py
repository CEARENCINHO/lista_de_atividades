# Desenvolva um algoritmo que solicite ao usuário um número inteiro e verifique
# se o número digitado é par. Se o número for ímpar,
# levante uma exceção personalizada
# com uma mensagem de erro
# apropriada. Em seguida, imprima uma mensagem informando que o número digitado é
# par.

class NumeroNaoPar(Exception):
    pass

try:
    num = int(input('Digite um numero: '))
    if (num % 2) != 0:
        raise NumeroNaoPar(f'Numero digitado é impar!')

except NumeroNaoPar as e:
    print(f'ERROR {e}')

else: 
    print(f'Numero {num} é par!')
