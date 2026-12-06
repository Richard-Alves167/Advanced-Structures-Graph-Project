import math
import hashlib

class Filtragem:
    def __init__(self, qtdRegistros, taxaAlarmeFalso):
        self.qtdBits = math.ceil(-qtdRegistros * math.log(taxaAlarmeFalso) / (math.log(2) ** 2))
        self.qtdHashes = round(self.qtdBits / qtdRegistros * math.log(2))
        self.bits = bytearray(math.ceil(self.qtdBits / 8))

    def gerarPosicoes(self, identificador):
        codigo = hashlib.md5(identificador.encode()).hexdigest()
        numero1 = int(codigo[:16], 16)
        numero2 = int(codigo[16:], 16)
        posicoes = []
        for i in range(self.qtdHashes):
            posicoes.append((numero1 + i * numero2) % self.qtdBits)
        return posicoes

    def ligarBit(self, posicao):
        self.bits[posicao // 8] |= 1 << (posicao % 8)

    def bitLigado(self, posicao):
        return self.bits[posicao // 8] & (1 << (posicao % 8))

    def adicionar(self, identificador):
        for posicao in self.gerarPosicoes(identificador):
            self.ligarBit(posicao)

    def verificar(self, identificador):
        for posicao in self.gerarPosicoes(identificador):
            if not self.bitLigado(posicao):
                return "DEFINITIVAMENTE_DESCONHECIDO"
        return "POSSIVELMENTE_CONHECIDO"

    def memoriaUsada(self):
        return len(self.bits) / (1024 * 1024)

if __name__ == "__main__":
    qtdRegistros = int(input("Quantidade de registros: "))
    taxa = float(input("Taxa de alarmes falsos: "))
    filtro = Filtragem(qtdRegistros, taxa)
    print(f'''
    Quantidade de bits: {filtro.qtdBits}
    Funções hash: {filtro.qtdHashes}
    Memória: {filtro.memoriaUsada():.2f} MB
    ''')
    filtro.adicionar("USR-8F31A92C")
    filtro.adicionar("USR-92AC110F")
    for identificador in ["USR-8F31A92C", "USR-92AC110F", "USR-00000001", "USR-FFFFFFFF"]:
        print(f"{identificador}: {filtro.verificar(identificador)}")
