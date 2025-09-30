dados_imc = []
dado_temp = []
infor = ["nome","peso","altura","idade"]
 

def imc(dados_imc):

    print('\n')
    imc_indice = 0

    for i in range(len(dados_imc)):
        imc_indice = float(dados_imc[i][1]) / (float(dados_imc[i][2]) * float(dados_imc[i][2]))


        if imc_indice > 40:
            categoria = 'Obesidade (GRAU III)'
        elif imc_indice >= 35:
            categoria = "Obesidade (GRAU II)"
        elif imc_indice >= 30:
            categoria = ' Obesidade (GRAU I)'
        elif imc_indice >= 25:
            categoria = 'Sobrepeso'
        elif imc_indice >= 18.50:
            categoria = 'Peso adequado'
        elif imc_indice >= 17:
            categoria = 'Baixo peso (GRAU III)'
        elif imc_indice >= 16:
            categoria = 'Baixo peso (GRAU II)'
        else:
            categoria = 'Baixo peso (GRAU I)'


        print(f'{dados_imc[i][0]} - {dados_imc[i][3]} anos - {categoria}')


def coletar_dados(quantidade_pessoa):
    a = 0
    
    while a < quantidade_pessoa:

        dado_temp = []
        print(f'\nParticipante {a + 1}')
        for i in range(len(infor)):
            dado = input(f"Qual é seu {infor[i]} ")
            dado_temp.append(dado)

        dados_imc.append(dado_temp)
        a += 1

qnd = int(input('   Indice IMC \nQuantas pessoas: '))
coletar_dados(qnd)
imc(dados_imc)
