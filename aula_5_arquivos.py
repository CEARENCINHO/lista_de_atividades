# Não usei IA para fazer esse codigo, mas usei para tirar duvidas! SOMENTE!

# ------------ (Função para criar arquivo .TXT) -----------
def arquivo(nome_arquivo,modo,escrita):
    if modo == 'w' or modo == "a":
        with open(nome_arquivo,modo) as file:
            return file.write(escrita)
    elif modo == 'r':
        with open(nome_arquivo,"r") as file:
            return file.read()
    elif modo == 'r+Lista':
        with open(nome_arquivo,"r") as file:
            return file.readlines()


# ------------ (ENTRADA DE DADOS) -----------
while True:

    nome = input('Nome do aluno (digite "parar" para finalizar): ')

    if nome == 'parar':
        break
    else:
        arquivo("nota_aluno.txt","a",f'{nome}\n')

    print(f'Qual é a noma do aluno {nome}')

    for i in range(3):
        while True: 
            try:
                nt = int(input(f'Nota {i+1}: '))

                if nt > 10 or nt < 0:
                    raise ValueError
                else:
                    arquivo("nota_aluno.txt","a",f'{nt} ')
                    break

            except ValueError:
                print('Apenas nuemros e entre 0 a 10!')
    arquivo("nota_aluno.txt","a",'\n')


# ------------ (Tratamentos de dados) -----------

# tras o txt como lista
aluno_nota_lista = arquivo("nota_aluno.txt","r+Lista", None)
dados = [] 

# torna 
for linha in aluno_nota_lista:
    linha = linha.strip()
    dados.append(linha)


dados_aluno_nota = {}


for linha in range(0,len(dados),2): 
    
    nome = dados[linha]
    nota = dados[linha + 1].split(" ")
    nota = [int(n) for n in nota]
    dados_aluno_nota[nome] = nota 



# ------------ (Calculo e saida) -----------

# Calcular a média
nota_media = {}
for aluno_nome, aluno_nota in dados_aluno_nota.items():
    
    media = sum(aluno_nota) / len(aluno_nota)
    nota_media[aluno_nome] = media


# separar os aprovados, reprovado e exames
for aluno, nota in nota_media.items():
    if nota >= 7:
        arquivo("aluno_aprovado.txt","a",f"{aluno} = media {nota:.2f}\n")
    elif nota >= 5:
        arquivo("aluno_exame.txt","a",f"{aluno} = media {nota:.2f}\n") 
    else:
        arquivo("aluno_reprovado.txt","a",f"{aluno} = media {nota:.2f}\n") 
