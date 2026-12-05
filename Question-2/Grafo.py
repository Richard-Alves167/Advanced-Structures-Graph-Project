import random

class Grafo:
    def __init__(self, qtdVertices):
        self.vertices = list(range(qtdVertices))
        self.arestas = [] 

    def adicionarAresta(self, origem, destino, custo):
        if origem == destino:
            return 
        self.arestas.append((origem, destino, custo))

    def gerarArestasAleatorias(self, qtdArestas, custoMin=1, custoMax=20):
        while len(self.arestas) < qtdArestas:
            origem = random.choice(self.vertices)
            destino = random.choice(self.vertices)
            self.adicionarAresta(origem, destino, random.randint(custoMin, custoMax))

    def custoTotal(self):
        return sum(aresta[2] for aresta in self.arestas)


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