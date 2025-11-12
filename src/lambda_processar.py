# Importa a fila simuladaa
from .fila_simulada import obter_solicitacao

def lambda_processar_handler():
    """
    Simula a execução do Lambda 2, acionado pelo SQS.
    O Lambda lê a fila e processa a solicitação.
    """
    solicitacao = obter_solicitacao()

    if solicitacao is None:
        return "[LAMBDA 2] Fila vazia. Nenhum processamento necessário."
        
    print("\n--- [LAMBDA 2: PROCESSADOR] Processamento Assíncrono Iniciado ---")
    
    # Extração de dados (simulando a estrutura que viria da fila)
    modelo = solicitacao.get('modelo', 'Desconhecido')
    estado = solicitacao.get('estado', 'Desconhecido')
    solicitacao_id = solicitacao.get('id', 'N/A')
    
    print(f"  -> Processando ID: **{solicitacao_id}**")
    print(f"  -> Modelo: {modelo}, Estado: {estado}")
    
    # Lógica de Negócio Simplificada
    if estado.lower() == 'excelente':
        valor_estimado = 2500
        print(f"  -> **Oferta Aprovada!** Valor estimado: R$ {valor_estimado}")
    else:
        print(f"  -> Concluído. Necessário análise manual.")
        
    print("--- [LAMBDA 2: PROCESSADOR] Processamento Assíncrono Concluído ---\n")
    return f"Solicitação {solicitacao_id} processada."