import random

def gerarHistorico():
    with open("historico.txt", "w", encoding="utf-8") as arquivo:
        for i in range(2000000):
                dado = gerarDado()
                arquivo.write(f"{dado}\n")
                print(dado)

def gerarConsulta():
    with open("consulta.txt", "w", encoding="utf-8") as arquivo:
        for i in range(500000):
                dado = gerarDado()
                arquivo.write(f"{dado}\n")
                print(dado)

def gerarDado():
    possiveis = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',0,1,2,3,4,5,6,7,8,9]
    dado = 'USR-'
    for aleatorio in range(8):
        dado = dado+str(random.choice(possiveis))
    return dado

def gerarDadosVerificacao(quantidade):
    listaDados = []
    for i in range(quantidade):
        dado = gerarDado()
        listaDados.append(dado)
    return listaDados

if __name__ == "__main__":
#    gerarHistorico()
    gerarConsulta()