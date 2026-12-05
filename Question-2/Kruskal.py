class UnionFind:
    def __init__(self, qtdMunicipios):
        self.pai = list(range(qtdMunicipios + 1))
        self.rank = [0] * (qtdMunicipios + 1)
        self.qtdGrupos = qtdMunicipios

    def encontrar(self, municipio):
        while self.pai[municipio] != municipio:
            self.pai[municipio] = self.pai[self.pai[municipio]]
            municipio = self.pai[municipio]
        return municipio

    def unir(self, municipio1, municipio2):
        raiz1 = self.encontrar(municipio1)
        raiz2 = self.encontrar(municipio2)
        if raiz1 == raiz2:
            return False
        if self.rank[raiz1] < self.rank[raiz2]:
            raiz1, raiz2 = raiz2, raiz1
        self.pai[raiz2] = raiz1
        if self.rank[raiz1] == self.rank[raiz2]:
            self.rank[raiz1] += 1

        self.qtdGrupos -= 1
        return True

    def estaoConectados(self, municipio1, municipio2):
        return self.encontrar(municipio1) == self.encontrar(municipio2)

    def listarGrupos(self):
        grupos = {}
        for municipio in range(1, len(self.pai)):
            raiz = self.encontrar(municipio)
            if raiz not in grupos:
                grupos[raiz] = []
            grupos[raiz].append(municipio)
        return list(grupos.values())
