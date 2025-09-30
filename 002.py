# Desenvolva um algoritmo que solicite ao usuário que digite um número inteiro e divida 10 pelo
# número digitado. Se o número digitado for 0, levante uma exceção com uma mensagem de
# erro apropriada. Se o valor digitado estiver em outro formato, que não seja
# inteiro, levante
# uma exceção com uma mensagem de
# erro apropriada. Em seguida, imprima o resultado
# da divisão.

try:
    x = int(input('Digite um numero'))
    print(f'Resultado: {(10/x):.2f}')

except ZeroDivisionError as e:
    print(f'Error: {e}')

except ValueError:
    print(f'Error: digite somente inteiros') 

