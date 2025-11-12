README.md - SistemasWebProva: Microsserviços Assíncronos
Este repositório contém uma solução acadêmica para simular uma arquitetura de microsserviços utilizando o padrão Orientado a Eventos com processamento assíncrono (similar à arquitetura AWS com API Gateway, Lambda e SQS). O objetivo é demonstrar o desacoplamento e a separação de responsabilidades em um aplicativo de trocas de celular.


Arquitetura Simples (Microsserviços)O projeto simula a comunicação entre dois microsserviços Lambda através de uma fila SQS, garantindo que o envio da solicitação seja rápido, enquanto o cálculo e a validação ocorrem em segundo plano.ComponenteSimulação no CódigoFunção na ArquiteturaAPI Gateway / Lambda 1src/api_gateway_simulado.pyMicrosserviço de Entrada. Recebe a requisição do usuário e publica imediatamente na fila. Responde rapidamente ao cliente (HTTP 202).SQS (Fila)src/fila_simulada.pyComponente de Desacoplamento. Bufferiza as solicitações, garantindo que o processamento lento não afete a experiência do usuário.Lambda 2src/lambda_processar.pyMicrosserviço de Processamento. Faz o polling da fila e executa a lógica de negócio principal (validação, cálculo de valor de troca, etc.).

Com prazer! Aqui está um modelo de README.md baseado no escopo da sua simulação acadêmica de microsserviços.📄 README.md - SistemasWebProva: Microsserviços AssíncronosEste repositório contém uma solução acadêmica para simular uma arquitetura de microsserviços utilizando o padrão Orientado a Eventos com processamento assíncrono (similar à arquitetura AWS com API Gateway, Lambda e SQS). O objetivo é demonstrar o desacoplamento e a separação de responsabilidades em um aplicativo de trocas de celular.🏗️ Arquitetura Simples (Microsserviços)O projeto simula a comunicação entre dois microsserviços Lambda através de uma fila SQS, garantindo que o envio da solicitação seja rápido, enquanto o cálculo e a validação ocorrem em segundo plano.ComponenteSimulação no CódigoFunção na ArquiteturaAPI Gateway / Lambda 1src/api_gateway_simulado.pyMicrosserviço de Entrada. Recebe a requisição do usuário e publica imediatamente na fila. Responde rapidamente ao cliente (HTTP 202).SQS (Fila)src/fila_simulada.pyComponente de Desacoplamento. Bufferiza as solicitações, garantindo que o processamento lento não afete a experiência do usuário.Lambda 2src/lambda_processar.pyMicrosserviço de Processamento. Faz o polling da fila e executa a lógica de negócio principal (validação, cálculo de valor de troca, etc.).🚀 Como ExecutarA solução não exige dependências externas (como Docker ou AWS SDKs), utilizando apenas módulos padrão do Python para simular os serviços.Pré-requisitoPython 3.xPassosClone ou navegue até o diretório raiz do projeto:Bashcd SistemasWebProva/
Execute o arquivo que contém a simulação do fluxo completo (API Gateway e o Loop de Processamento):Bashpython -m src.api_gateway_simulado
SaídaA execução irá simular o envio de múltiplas requisições (Lambdas 1) e, em seguida, a leitura e processamento dessas requisições pelo Lambda 2, demonstrando o fluxo de forma assíncrona no console.

Estrutura do Projeto
SistemasWebProva/
│
├── README.md                   # Este arquivo
│
├── docs/
│   ├── README.md               # Documentação e detalhes técnicos
│   └── arquitetura.png          # Diagrama visual da arquitetura
│
├── schema/
│   └── troca_celular.json      # Schema JSON com o formato de dados esperado
│
└── src/
    ├── api_gateway_simulado.py # Simulação do Lambda 1 e o fluxo de teste.
    ├── fila_simulada.py        # Módulo que simula a Fila SQS.
    └── lambda_processar.py     # Simulação do Lambda 2 (a função de processamento).
🎓 Conceitos Acadêmicos Ilustrados
O projeto foca na demonstração dos seguintes princípios de arquitetura de microsserviços e sistemas distribuídos:

Desacoplamento: A entrada de dados (Lambda 1) é separada da lógica de processamento (Lambda 2) pela fila, tornando os serviços independentes.

Assincronicidade: O usuário obtém uma resposta imediata, enquanto o trabalho pesado é agendado para execução em segundo plano.

Separação de Responsabilidades (Single Responsibility Principle): Cada Lambda tem uma tarefa bem definida (um só envia para a fila, o outro só processa o que está na fila).