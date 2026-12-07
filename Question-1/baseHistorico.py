import os
import time
import sqlite3

pastaAtual = os.path.dirname(os.path.abspath(__file__))

def criarBancodeDados(nomeBanco="historico.db"):
    conexao = sqlite3.connect(os.path.join(pastaAtual, nomeBanco))
    conexao.execute("CREATE TABLE IF NOT EXISTS historico (identificador TEXT PRIMARY KEY)")
    return conexao

def carregarHistorico(conexao, nomeArquivo):
    conexao.execute("DELETE FROM historico")
    lote = []
    with open(os.path.join(pastaAtual, nomeArquivo), "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            lote.append((linha.strip(),))
            if len(lote) == 10000:
                conexao.executemany("INSERT OR IGNORE INTO historico VALUES (?)", lote)
                lote = []
    conexao.executemany("INSERT OR IGNORE INTO historico VALUES (?)", lote)
    conexao.commit()

def existe(conexao, identificador):
    resultado = conexao.execute("SELECT 1 FROM historico WHERE identificador = ?", (identificador,)).fetchone()
    return resultado is not None

def quantidade(conexao):
    return conexao.execute("SELECT COUNT(*) FROM historico").fetchone()[0]

if __name__ == "__main__":
    conexao = criarBancodeDados()
    opcao = ""
    while opcao != "0":
        opcao = input('''
    1 - Carregar histórico
    2 - Verificar identificador
    3 - Ver quantidade de identificadores
    0 - Sair
    Opção: ''')
        if opcao == "1":
            inicio = time.time()
            carregarHistorico(conexao, "historico.txt")
            tempo = time.time() - inicio
            print(f"Histórico carregado em {tempo:.2f} s")
        elif opcao == "2":
            identificador = input("Identificador: ")
            if existe(conexao, identificador):
                print(f"{identificador}: ENCONTRADO")
            else:
                print(f"{identificador}: NÃO_ENCONTRADO")
        elif opcao == "3":
            print(f"Identificadores na base: {quantidade(conexao)}")
    conexao.close()
