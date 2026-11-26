from geradorDados import gerarDado, gerarDadosVerificacao
#O sistema poderá ocasionalmente considerar 
#suspeito um identificador que nunca foi registrado,
#mas jamais poderá descartar como 
#desconhecido um identificador que efetivamente esteja presente no conjunto de registros históricos.

def verificarIdentificadorHistorico(identificador):
    quantidadeVerificado = 0
    with open("historico.txt", "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            quantidadeVerificado += 1
            if linha.strip() == identificador:
                print(f"Identificador encontrado no histórico: {identificador}")
                print(f"Quantidade de identificadores verificados no histórico: {quantidadeVerificado}")
                return 'ENCONTRADO'
        print(f"Identificador não encontrado no histórico: {identificador}")
        print(f"Quantidade de identificadores verificados no histórico: {quantidadeVerificado}")
        return 'NÃO_ENCONTRADO'

def verificarIdentificadorConsulta(identificador):
    quantidadeVerificado = 0
    with open("consulta.txt", "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            quantidadeVerificado += 1
            if linha.strip() == identificador:
                print(f"Identificador encontrado na consulta: {identificador}")
                print(f"Quantidade de identificadores verificados na consulta: {quantidadeVerificado}")
                return 'POSSIVELMENTE_CONHECIDO'
        print(f"Identificador não encontrado na consulta: {identificador}")
        print(f"Quantidade de identificadores verificados na consulta: {quantidadeVerificado}")
        return 'DEFINITIVAMENTE_DESCONHECIDO'

def realizarVerificacao(identificador):
    resultado_consulta = verificarIdentificadorConsulta(identificador)
    if (resultado_consulta == 'POSSIVELMENTE_CONHECIDO'):
        resultado_historico = verificarIdentificadorHistorico(identificador)
        if (resultado_historico == 'ENCONTRADO'):
            return resultado_consulta, 'ENCONTRADO'
        return resultado_consulta, 'NÃO_ENCONTRADO'
    else:
        return 'DEFINITIVAMENTE_DESCONHECIDO', 'DISPENSADO'
#alarme false é aparecer em possivel conhecido e depois não apareecer em consulta

def sistemaSentinelaCybersecurity():
    quantidadeGerador = int(input("Quantidade de identificadores a verificar: "))
    identificadores_para_verificar = gerarDadosVerificacao(quantidadeGerador)
    lista_resultados = []
    for identificador in identificadores_para_verificar:
        resultado_consulta, resultado_historico = realizarVerificacao(identificador)
        lista_resultados.append((identificador, resultado_consulta, resultado_historico))
        print(f"Resultado da verificação para {identificador}: {resultado_historico}")
    print("Resultados finais da verificação:")
    for identificador, resultado_consulta, resultado_historico in lista_resultados:
        print(f"{identificador}\nClassificação: {resultado_consulta}\nVerificação Definitiva: {resultado_historico}")
    print("Quantidade de consultas processadas: {}".format(len([r for r in lista_resultados if r[1] == 'POSSIVELMENTE_CONHECIDO'])))
    print("Verificações definitivas realizadas: {}".format(len([r for r in lista_resultados if r[1] == 'ENCONTRADO'])))
    print("Ocorrências de alarmes falsos: {}".format(len([r for r in lista_resultados if r[1] == 'NÃO_ENCONTRADO'])))

