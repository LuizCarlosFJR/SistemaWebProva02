import json
import uuid
from .fila_simulada import adicionar_solicitacao
from .lambda_processar import lambda_processar_handler

# Simulação do Lambda 1 (Acionado pelo API Gateway)
def lambda_solicitar_troca(dados_body):
    """
    Simula o Lambda 1: Recebe dados do API Gateway e publica na fila.
    """
    print("[LAMBDA 1: SOLICITADOR] Requisição recebida do API Gateway.")
    
    # 1. Validação (Simulação de schema/entrada)
    if not all(k in dados_body for k in ('modelo', 'estado')):
        return {'statusCode': 400, 'body': 'Erro: Campos [modelo] e [estado] são obrigatórios.'}

    # 2. Preparação da Mensagem
    solicitacao_data = {
        'id': str(uuid.uuid4())[:8],  # ID único para a solicitação
        'modelo': dados_body['modelo'],
        'estado': dados_body['estado']
    }
    
    # 3. Envio para a Fila (Simulação de Envio para SQS)
    adicionar_solicitacao(solicitacao_data)
    
    # Resposta rápida ao cliente (Assíncrono)
    return {
        'statusCode': 202, # Accepted (Aceito para processamento)
        'body': f'Solicitação {solicitacao_data["id"]} enviada para processamento assíncrono.'
    }

# --- Simulação de Fluxo Principal ---

def simular_fluxo_troca():
    print("==============================================")
    print("  SIMULAÇÃO DE MICROSSERVIÇOS AWS (ACADÊMICO) ")
    print("==============================================")
    
    # Simulação 1: Uma requisição recebida pelo API Gateway
    print("\n[FLUXO 1] Cliente envia solicitação 'Excelente':")
    evento_api_1 = {'modelo': 'iPhone 15', 'estado': 'Excelente'}
    response_1 = lambda_solicitar_troca(evento_api_1)
    print(f"  -> Resposta API: {response_1['statusCode']} - {response_1['body']}")
    
    # Simulação 2: Outra requisição
    print("\n[FLUXO 2] Cliente envia solicitação 'Bom':")
    evento_api_2 = {'modelo': 'Galaxy S23', 'estado': 'Bom'}
    response_2 = lambda_solicitar_troca(evento_api_2)
    print(f"  -> Resposta API: {response_2['statusCode']} - {response_2['body']}")

    # ----------------------------------------------------------------
    # Simulação do Processamento Assíncrono (Lambda 2)
    # ----------------------------------------------------------------
    
    print("\n--- INÍCIO DO POLLING/PROCESSAMENTO DO LAMBDA 2 ---")
    
    # Lambda 2 é acionado/faz polling duas vezes para processar as duas mensagens na fila
    
    print("\n[POLL 1] Simulação de acionamento do Lambda 2:")
    lambda_processar_handler()
    
    print("\n[POLL 2] Simulação de acionamento do Lambda 2:")
    lambda_processar_handler()
    
    print("\n[POLL 3] Tentativa final de acionamento do Lambda 2:")
    lambda_processar_handler()
    
    print("\n==============================================")
    print("  SIMULAÇÃO CONCLUÍDA")
    print("==============================================")


# Bloco de execução principal para iniciar a simulação
if __name__ == '__main__':
    # Você deve rodar este arquivo para iniciar a simulação do fluxo.
    simular_fluxo_troca()