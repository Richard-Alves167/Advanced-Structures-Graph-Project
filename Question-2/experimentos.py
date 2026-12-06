import os
import time
import tracemalloc
from Grafo import Grafo
from conectaBrasil import lerRede

pastaAtual = os.path.dirname(os.path.abspath(__file__))

testes = [
    ("A", 100, 500, False),
    ("B", 5000, 25000, False),
    ("C", 50000, 250000, False),
    ("D", 100, 500, True),
]

def gerarCenario(nome, qtdMunicipios, qtdConexoes, desconectada):
    grafo = Grafo(qtdMunicipios)
    grafo.gerarArestasAleatorias(qtdConexoes, desconectada=desconectada)
    nomeArquivo = f"cenario{nome}.txt"
    grafo.salvarArquivo(os.path.join(pastaAtual, nomeArquivo))
    return nomeArquivo

def medirTempo(nomeArquivo):
    inicio = time.time()
    grafo, qtdConexoes = lerRede(nomeArquivo)
    conexoesEscolhidas, historico, unionFind = grafo.kruskal()
    tempo = time.time() - inicio
    return qtdConexoes, conexoesEscolhidas, unionFind, tempo

def medirMemoria(nomeArquivo):
    tracemalloc.start()
    grafo, qtdConexoes = lerRede(nomeArquivo)
    grafo.kruskal()
    memoria = tracemalloc.get_traced_memory()[1] / (1024 * 1024)
    tracemalloc.stop()
    return memoria

def mostrarCenario(nome, qtdMunicipios, qtdConexoes, conexoesEscolhidas, unionFind, tempo, memoria):
    custo = sum(conexao[2] for conexao in conexoesEscolhidas)
    print(f'''
    Cenário {nome}
    Municípios: {qtdMunicipios}
    Conexões disponíveis: {qtdConexoes}
    Tempo de processamento: {tempo:.4f} s
    Memória consumida: {memoria:.2f} MB
    Conexões selecionadas: {len(conexoesEscolhidas)}
    Conexões descartadas: {qtdConexoes - len(conexoesEscolhidas)}
    Custo final: {custo}
    Situação: { "REDE COMPLETAMENTE CONECTADA" if unionFind.qtdGrupos == 1 else f"PROJETO INVIÁVEL ({unionFind.qtdGrupos} grupos)" }
    ''')

if __name__ == "__main__":
    for nome, qtdMunicipios, qtdConexoes, desconectada in testes:
        nomeArquivo = gerarCenario(nome, qtdMunicipios, qtdConexoes, desconectada)
        qtdConexoes, conexoesEscolhidas, unionFind, tempo = medirTempo(nomeArquivo)
        memoria = medirMemoria(nomeArquivo)
        mostrarCenario(nome, qtdMunicipios, qtdConexoes, conexoesEscolhidas, unionFind, tempo, memoria)
