import os
from Grafo import Grafo

pastaAtual = os.path.dirname(os.path.abspath(__file__))

def verDados():
    qtdMunicipios = int(input("Digite a quantidade de municípios: "))
    qtdConexoes = int(input("Digite a quantidade de conexões: "))
    desconectada = input("Gerar rede desconectada? (s/n): ").lower() == "s"
    return qtdMunicipios, qtdConexoes, desconectada

if __name__ == "__main__":
    qtdMunicipios, qtdConexoes, desconectada = verDados()
    grafo = Grafo(qtdMunicipios)
    grafo.gerarArestasAleatorias(qtdConexoes, desconectada=desconectada)
    grafo.salvarArquivo(os.path.join(pastaAtual, "rede.txt"))
    print(f"{qtdMunicipios} municípios e {qtdConexoes} conexões")
    if desconectada:
        print(f"{qtdMunicipios} ficou isolado")
