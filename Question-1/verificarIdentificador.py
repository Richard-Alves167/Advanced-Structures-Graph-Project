from geradorDados import gerarDado, gerarDadosVerificacao
#O sistema poderá ocasionalmente considerar 
#suspeito um identificador que nunca foi registrado,
#mas jamais poderá descartar como 
#desconhecido um identificador que efetivamente esteja presente no conjunto de registros históricos.

def verificarIdentificadorHistorico(identificador):
    with open("historico.txt", "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
                if linha.strip() == identificador:
                    print(f"Identificador encontrado no histórico: {identificador}")
                    return 'POSSIVELMENTE_CONHECIDO'
        print(f"Identificador não encontrado no histórico: {identificador}")
        return 'DEFINITIVAMENTE_DESCONHECIDO'

def verificarIdentificadorConsulta(identificador):
    with open("consulta.txt", "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
                if linha.strip() == identificador:
                    print(f"Identificador encontrado na consulta: {identificador}")
                    return 'CONHECIDO'
        print(f"Identificador não encontrado na consulta: {identificador}")
        return 'DEFINITIVAMENTE_DESCONHECIDO'

def realizarVerificacao(identificador):
    resultado_historico = verificarIdentificadorHistorico(identificador)

    if (resultado_historico == 'POSSIVELMENTE_CONHECIDO'):
        resultado_consulta = verificarIdentificadorConsulta(identificador)
        if (resultado_consulta == 'CONHECIDO'):
            return 'CONHECIDO'
        return 'ALARME_FALSO'
    else:
        return 'DEFINITIVAMENTE_DESCONHECIDO'
#alarme false é aparecer em possivel conhecido e depois não apareecer em consulta

