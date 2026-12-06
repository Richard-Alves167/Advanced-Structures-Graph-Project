import random
from Kruskal import UnionFind 

class Grafo:
    def __init__(self, qtdVertices):
        self.vertices = list(range(1, qtdVertices + 1))
        self.arestas = [] 

    def adicionarAresta(self, origem, destino, custo):
        if origem == destino:
            return 
        self.arestas.append((origem, destino, custo))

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

    def custoTotal(self):
        return sum(aresta[2] for aresta in self.arestas)

    def kruskal(self):
        conexoesOrdenadas = sorted(self.arestas, key=lambda x: x[2])
        unionFind = UnionFind(len(self.vertices))
        conexoesEscolhidas = []
        historico = []

        for conexao in conexoesOrdenadas:
            if unionFind.unir(conexao[0], conexao[1]):
                conexoesEscolhidas.append(conexao)
                historico.append((conexao, unionFind.qtdGrupos))
                if unionFind.qtdGrupos == 1:
                    break

        return conexoesEscolhidas, historico, unionFind    

if __name__ == "__main__":
    qtdVertices = int(input("Digite a quantidade de municípios: "))
    qtdArestas = int(input("Digite a quantidade de conexões: "))
    grafo = Grafo(qtdVertices)
    grafo.gerarArestasAleatorias(qtdArestas)
    print("Mapa gerado")
    print(f"Quantidade de municípios: {qtdVertices}, Quantidade de conexões: {qtdArestas}")
    print("Conexões geradas:")
    for aresta in grafo.arestas:
        print(f"{aresta[0]} <-> {aresta[1]} | custo: {aresta[2]}")