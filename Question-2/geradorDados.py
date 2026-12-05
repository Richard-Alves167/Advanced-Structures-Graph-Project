import random

def gerarArestasAleatorias(self, qtdArestas, custoMin=1, custoMax=20, desconectada=False):
    qtdMunicipios = len(self.vertices)
    if desconectada:
        qtdMunicipios -= 1 
    for municipio in range(2, qtdMunicipios + 1):
        self.adicionarAresta(municipio, random.randint(1, municipio - 1), random.randint(custoMin, custoMax))

    while len(self.arestas) < qtdArestas:
        origem = random.randint(1, qtdMunicipios)
        destino = random.randint(1, qtdMunicipios)
        self.adicionarAresta(origem, destino, random.randint(custoMin, custoMax))

def salvarArquivo(self, caminho):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write(f"{len(self.vertices)} {len(self.arestas)}\n")
        for origem, destino, custo in self.arestas:
            arquivo.write(f"{origem} {destino} {custo}\n")

def gerarMunicipiosConexoes():
    qtdMunicipios = int(input("Digite a quantidade de municípios: "))
    qtdConexoes = int(input("Digite a quantidade de conexões: "))
    return qtdMunicipios, qtdConexoes

def gerarMunicipios(qtdMunicipios):
     listaMunicipios = []
     for i in range(qtdMunicipios):
        listaMunicipios.append(i)
     return listaMunicipios

def gerarMapa():
    qtdMunicipios, qtdConexoes = gerarMunicipiosConexoes()
    municipios = gerarMunicipios(qtdMunicipios)
    conexões = gerarConexões(municipios, qtdConexoes)
    print("Mapa gerado com sucesso!")
    print(qtdMunicipios, qtdConexoes)
    print("Conexões geradas:")
    for conexao in conexões:
        print(f"{conexao[0]} <-> {conexao[1]} | custo: {conexao[2]}")
    return municipios, conexões

def mostrarEcolha(conexao, municipiosRestantes):
    print(f'''
    Conexão: {conexao[0]} - {conexao[1]}
    Custo: {conexao[2]}
    Grupos independentes restantes: {municipiosRestantes}
    ''')

def verificarAlgoritmoKruskal(municipios, conexões):
    conexoesOrdenadas = sorted(conexões, key=lambda x: x[2])
    conexoesEscolhidas = []
    todosConectados = False
    qtdMunicipios = len(municipios)
    municipiosConectados = set()
    for conexao in conexoesOrdenadas:
        if conexao[0] not in municipiosConectados or conexao[1] not in municipiosConectados:
            conexoesEscolhidas.append(conexao)
            municipiosConectados.add(conexao[0])
            municipiosConectados.add(conexao[1])
            mostrarEcolha(conexao,(qtdMunicipios - len(municipiosConectados)))
    if len(municipiosConectados) == len(set([conexao[0] for conexao in conexões] + [conexao[1] for conexao in conexões])):
        todosConectados = True
    return conexoesEscolhidas, todosConectados

def resultadoKruskal(municipios, conexões, conexõesSelecionadas, todosConectados):
    totalCustoTodasConexoes = sum(conexao[2] for conexao in conexões)
    totalCusto = sum(conexao[2] for conexao in conexõesSelecionadas)
    economia = totalCustoTodasConexoes - totalCusto
    print(f'''
    == CONECTA BRASIL ===

    Municípios analisados: {len(municipios)}
    Conexões disponíveis: {len(conexões)}

    Conexões selecionadas:

    ''')
    for conexao in conexõesSelecionadas:
        print(f"{conexao[0]} - {conexao[1]} | Custo: {conexao[2]}")
    print(f'''
    ----------------------------

    Total de conexões: {len(conexõesSelecionadas)}
    Custo total: {totalCusto}

    Custo de todas as conexões: {totalCustoTodasConexoes}
    Economia obtida: {economia}
    Economia percentual: {((economia)/totalCustoTodasConexoes*100):.2f}%

    Situação: { "REDE COMPLETAMENTE CONECTADA" if todosConectados else "REDE NÃO CONECTADA" }
    ''')
    
if __name__ == "__main__":
    municipios, conexões = gerarMapa()
    conexõesSelecionadas, todosConectados = verificarAlgoritmoKruskal(municipios, conexões)
    resultadoKruskal(municipios, conexões, conexõesSelecionadas, todosConectados)