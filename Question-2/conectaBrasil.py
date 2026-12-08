import os
from Grafo import Grafo

pastaAtual = os.path.dirname(os.path.abspath(__file__))

def lerRede(nomeArquivo):
    with open(os.path.join(pastaAtual, nomeArquivo), "r", encoding="utf-8") as arquivo:
        qtdMunicipios, qtdConexoes = map(int, arquivo.readline().split())
        grafo = Grafo(qtdMunicipios)
        for i in range(qtdConexoes):
            origem, destino, custo = map(int, arquivo.readline().split())
            grafo.adicionarAresta(origem, destino, custo)
    return grafo, qtdConexoes

def salvarHistorico(historico):
    with open(os.path.join(pastaAtual, "historico.txt"), "w", encoding="utf-8") as arquivo:
        for conexao, gruposRestantes in historico:
            arquivo.write(f"Conexão: {conexao[0]} - {conexao[1]}\n")
            arquivo.write(f"Custo: {conexao[2]}\n")
            arquivo.write(f"Grupos independentes restantes: {gruposRestantes}\n\n")

def mostrarResultado(grafo, qtdConexoes, conexoesEscolhidas, unionFind):
    totalCusto = sum(conexao[2] for conexao in conexoesEscolhidas)
    totalCustoTodasConexoes = grafo.custoTotal()
    print(f'''=== CONECTA BRASIL ===

Municípios analisados: {len(grafo.vertices)}
Conexões disponíveis: {qtdConexoes}

Conexões selecionadas:
''')
    for conexao in conexoesEscolhidas:
        print(f"{conexao[0]} - {conexao[1]} | Custo: {conexao[2]}")
    print(f'''
----------------------------

Total de conexões: {len(conexoesEscolhidas)}
Custo total: {totalCusto}
''')
    if unionFind.qtdGrupos == 1:
        economia = totalCustoTodasConexoes - totalCusto
        porcentagem = 0
        if totalCustoTodasConexoes > 0:
            porcentagem = f"{economia / totalCustoTodasConexoes * 100:.2f}".replace(".", ",")
        print(f'''Custo de todas as conexões: {totalCustoTodasConexoes}
Economia obtida: {economia}
Economia percentual: {porcentagem}%

Situação: REDE COMPLETAMENTE CONECTADA''')
    else:
        grupos = unionFind.listarGrupos()
        print(f"Situação: PROJETO INVIÁVEL, existem {len(grupos)} grupos isolados\n")
        for i, grupo in enumerate(grupos, start=1):
            print(f"Grupo {i}: {grupo}")

def consultarConectividade(unionFind):
    while input("\nDeseja consultar se dois municípios estão conectados? (s/n): ") == "s":
        municipio1 = int(input("Primeiro município: "))
        municipio2 = int(input("Segundo município: "))
        if unionFind.estaoConectados(municipio1, municipio2):
            print(f"{municipio1} e {municipio2} estão conectados")
        else:
            print(f"{municipio1} e {municipio2} não estão conectados")

if __name__ == "__main__":
    grafo, qtdConexoes = lerRede("rede.txt")
    conexoesEscolhidas, historico, unionFind = grafo.kruskal()
    mostrarResultado(grafo, qtdConexoes, conexoesEscolhidas, unionFind)
    salvarHistorico(historico)
    consultarConectividade(unionFind)
