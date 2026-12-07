import time
from baseHistorico import criarBancodeDados, carregarHistorico, quantidade
from sentinela import montarFiltro, consultarArquivo

taxas = [0.05, 0.01, 0.001]

def rodarExperimento(conexao, qtdRegistros, taxa):
    inicio = time.time()
    filtro = montarFiltro(qtdRegistros, taxa, "historico.txt")
    tempoInsercao = time.time() - inicio

    inicio = time.time()
    qtdConsultas, qtdDispensadas, qtdEncontrados, qtdAlarmesFalsos = consultarArquivo(filtro, conexao, "consulta.txt")
    tempoConsulta = time.time() - inicio

    qtdDefinitivas = qtdEncontrados + qtdAlarmesFalsos
    taxaObservada = qtdAlarmesFalsos / (qtdDispensadas + qtdAlarmesFalsos) * 100
    return (taxa, filtro.memoriaUsada(), tempoInsercao, tempoConsulta, qtdDispensadas, qtdDefinitivas, qtdAlarmesFalsos, taxaObservada)

def mostrarExperimento(resultado):
    taxa, memoria, tempoInsercao, tempoConsulta, qtdDispensadas, qtdDefinitivas, qtdAlarmesFalsos, taxaObservada = resultado
    print(f'''
    Taxa configurada: {taxa * 100}%
    Memória do filtro: {memoria:.2f} MB
    Tempo de inserção: {tempoInsercao:.2f} s
    Tempo de consulta: {tempoConsulta:.2f} s
    Consultas dispensadas: {qtdDispensadas}
    Verificações definitivas: {qtdDefinitivas}
    Alarmes falsos: {qtdAlarmesFalsos}
    Taxa observada: {taxaObservada:.3f}%
    ''')

def mostrarComparacao(resultados):
    print("=== COMPARAÇÃO ===\n")
    print("Taxa | Memória (MB) | Inserção (s) | Consulta (s) | Dispensadas | Definitivas | Alarmes falsos | Taxa observada")
    for taxa, memoria, tempoInsercao, tempoConsulta, qtdDispensadas, qtdDefinitivas, qtdAlarmesFalsos, taxaObservada in resultados:
        print(f"{taxa * 100}% | {memoria:.2f} | {tempoInsercao:.2f} | {tempoConsulta:.2f} | {qtdDispensadas} | {qtdDefinitivas} | {qtdAlarmesFalsos} | {taxaObservada:.3f}%")

if __name__ == "__main__":
    conexao = criarBancodeDados()
    if quantidade(conexao) == 0:
        print("Carregando histórico no banco de dados...")
        carregarHistorico(conexao, "historico.txt")
    qtdRegistros = quantidade(conexao)

    resultados = []
    for taxa in taxas:
        print(f"Rodando experimento com {taxa * 100}%...")
        resultado = rodarExperimento(conexao, qtdRegistros, taxa)
        mostrarExperimento(resultado)
        resultados.append(resultado)

    mostrarComparacao(resultados)
    conexao.close()
