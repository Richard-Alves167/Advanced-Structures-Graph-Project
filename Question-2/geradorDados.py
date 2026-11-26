import random

def gerarConexões(municipios, qtdConexoes):
    conexões = []
    for i in range(qtdConexoes):
        municipio1 = random.choice(municipios)
        municipio2 = random.choice(municipios)
        if municipio1 != municipio2 and (municipio1, municipio2) not in conexões and (municipio2, municipio1) not in conexões:
            conexões.append((municipio1, municipio2, random.randint(1, 20)))
    return conexões


def gerarMunicipiosConexoes():
    qtdMunicipios = int((input("Digite a quantidade de municípios: ")))
    qtdConexoes = int((input("Digite a quantidade de conexões: ")))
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
    return qtdMunicipios, qtdConexoes, conexões



if __name__ == "__main__":
    gerarMapa()
    