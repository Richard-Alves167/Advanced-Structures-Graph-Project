import os
import random

pastaAtual = os.path.dirname(os.path.abspath(__file__))

def gerarDado():
    possiveis = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',0,1,2,3,4,5,6,7,8,9]
    dado = 'USR-'
    for aleatorio in range(8):
        dado = dado+str(random.choice(possiveis))
    return dado

def gerarHistorico(qtdHistorico, qtdConhecidos):
    conhecidos = []
    intervalo = qtdHistorico // qtdConhecidos
    with open(os.path.join(pastaAtual, "historico.txt"), "w", encoding="utf-8") as arquivo:
        for linha in range(qtdHistorico):
            dado = gerarDado()
            arquivo.write(f"{dado}\n")
            if linha % intervalo == 0 and len(conhecidos) < qtdConhecidos:
                conhecidos.append(dado)
    return conhecidos

def gerarConsulta(qtdConsulta, conhecidos):
    consultas = conhecidos.copy()
    while len(consultas) < qtdConsulta:
        consultas.append(gerarDado())
    random.shuffle(consultas)
    with open(os.path.join(pastaAtual, "consulta.txt"), "w", encoding="utf-8") as arquivo:
        for dado in consultas:
            arquivo.write(f"{dado}\n")

def gerarDadosVerificacao(quantidade):
    listaDados = []
    for i in range(quantidade):
        listaDados.append(gerarDado())
    return listaDados

if __name__ == "__main__":
    qtdHistorico = int(input("Quantidade de identificadores no histórico:"))
    qtdConsulta = int(input("Quantidade de identificadores na consulta:"))
    porcentagem = float(input("Porcentagem da consulta que está no histórico:"))
    qtdConhecidos = int(qtdConsulta * porcentagem / 100)
    conhecidos = gerarHistorico(qtdHistorico, qtdConhecidos)
    gerarConsulta(qtdConsulta, conhecidos)
    print(f'''
    historico.txt: {qtdHistorico} identificadores
    consulta.txt: {qtdConsulta} identificadores
    Conhecidos: {qtdConhecidos}
    Desconhecidos: {qtdConsulta - qtdConhecidos}
    ''')