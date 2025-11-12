import queue

# Cria uma fila thread-safe para simular o SQS
# Esta fila armazenará as solicitações de troca pendentes.
FILA_TROCA = queue.Queue()

def adicionar_solicitacao(dados_solicitacao):
    """Adiciona um item na fila (simulação de 'sqs.send_message')."""
    FILA_TROCA.put(dados_solicitacao)
    print(f"[FILA SQS SIMULADA] Solicitação adicionada na fila. Tamanho: {FILA_TROCA.qsize()}")

def obter_solicitacao():
    """Obtém e remove um item da fila (simulação de 'sqs.receive_message' e exclusão)."""
    try:
        # Tenta obter um item sem bloquear (timeout = 0.1s)
        item = FILA_TROCA.get(timeout=0.1)
        return item
    except queue.Empty:
        return None

def fila_vazia():
    """Verifica se a fila está vazia."""
    return FILA_TROCA.empty()