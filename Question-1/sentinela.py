import os
import time
from filtragemDados import Filtragem
from baseHistorico import criarBancodeDados, carregarHistorico, existe, quantidade

pastaAtual = os.path.dirname(os.path.abspath(__file__))

def montarFiltro(qtdRegistros, taxa, nomeArquivo):
    filtro = Filtragem(qtdRegistros, taxa)
    with open(os.path.join(pastaAtual, nomeArquivo), "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            filtro.adicionar(linha.strip())
    return filtro

def verificarIdentificador(filtro, conexao, identificador):
    classificacao = filtro.verificar(identificador)
    if classificacao == "DEFINITIVAMENTE_DESCONHECIDO":
        return classificacao, "DISPENSADA"
    if existe(conexao, identificador):
        return classificacao, "ENCONTRADO"
    return classificacao, "NÃO_ENCONTRADO"

def consultarArquivo(filtro, conexao, nomeArquivo):
    qtdConsultas = 0
    qtdDispensadas = 0
    qtdEncontrados = 0
    qtdAlarmesFalsos = 0
    with open(os.path.join(pastaAtual, nomeArquivo), "r", encoding="utf-8") as arquivo:
        with open(os.path.join(pastaAtual, "resultado.txt"), "w", encoding="utf-8") as saida:
            for linha in arquivo:
                identificador = linha.strip()
                classificacao, verificacao = verificarIdentificador(filtro, conexao, identificador)
                saida.write(f"{identificador} | {classificacao} | {verificacao}\n")
                qtdConsultas += 1
                if verificacao == "DISPENSADA":
                    qtdDispensadas += 1
                elif verificacao == "ENCONTRADO":
                    qtdEncontrados += 1
                else:
                    qtdAlarmesFalsos += 1
    return qtdConsultas, qtdDispensadas, qtdEncontrados, qtdAlarmesFalsos

def mostrarRelatorio(filtro, taxa, tempoFiltro, tempoConsulta, qtdConsultas, qtdDispensadas, qtdEncontrados, qtdAlarmesFalsos):
    qtdDefinitivas = qtdEncontrados + qtdAlarmesFalsos
    qtdDesconhecidos = qtdDispensadas + qtdAlarmesFalsos
    taxaObservada = 0.0
    if qtdDesconhecidos > 0:
        taxaObservada = qtdAlarmesFalsos / qtdDesconhecidos * 100
    print(f'''=== RELATÓRIO DA OPERAÇÃO SENTINELA ===

Taxa de alarmes falsos configurada: {taxa * 100}%
Tamanho do filtro: {filtro.qtdBits} bits
Funções hash: {filtro.qtdHashes}
Memória do filtro: {filtro.memoriaUsada():.2f} MB
Tempo de montagem do filtro: {tempoFiltro:.2f} s

Consultas realizadas: {qtdConsultas}
Consultas dispensadas: {qtdDispensadas}
Verificações definitivas: {qtdDefinitivas}
Encontrados no histórico: {qtdEncontrados}
Alarmes falsos: {qtdAlarmesFalsos}
Taxa observada de alarmes falsos: {taxaObservada:.3f}%
Tempo total das consultas: {tempoConsulta:.2f} s

Resultado de cada identificador salvo em resultado.txt''')

if __name__ == "__main__":
    qtdRegistros = int(input("Quantidade esperada de registros: "))
    taxa = float(input("Taxa de alarmes falsos (ex: 0.01 para 1%): "))

    conexao = criarBancodeDados()
    if quantidade(conexao) == 0:
        print("Carregando histórico no banco de dados...")
        carregarHistorico(conexao, "historico.txt")

    print("Montando o filtro...")
    inicio = time.time()
    filtro = montarFiltro(qtdRegistros, taxa, "historico.txt")
    tempoFiltro = time.time() - inicio

    opcao = ""
    while opcao != "0":
        opcao = input('''
        1 - Verificar um identificador
        2 - Verificar arquivo de consultas
        0 - Sair
        Opção: ''')
        if opcao == "1":
            identificador = input("Identificador: ")
            classificacao, verificacao = verificarIdentificador(filtro, conexao, identificador)
            print(f'''
            Identificador: {identificador}
            Classificação: {classificacao}
            Verificação definitiva: {verificacao}''')
        elif opcao == "2":
            inicio = time.time()
            qtdConsultas, qtdDispensadas, qtdEncontrados, qtdAlarmesFalsos = consultarArquivo(filtro, conexao, "consulta.txt")
            tempoConsulta = time.time() - inicio
            mostrarRelatorio(filtro, taxa, tempoFiltro, tempoConsulta, qtdConsultas, qtdDispensadas, qtdEncontrados, qtdAlarmesFalsos)
    conexao.close()
