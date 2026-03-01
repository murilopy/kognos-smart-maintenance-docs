📄 PRD: Kognos Smart Maintenance Docs (V2.0 - Industrial Pipeline)
1. Visão Geral
Este projeto estabelece um pipeline de processamento de documentos técnicos proprietário da Kognos. A solução foi desenvolvida manualmente para integrar serviços de visão e linguagem da Azure, permitindo a digitalização e interpretação de ativos de conhecimento industrial (manuais e databooks).

2. Pilares de Desenvolvimento (Autoria Própria)
Desenvolvimento Nativo: Implementação realizada inteiramente em ambiente local (IDE de preferência do desenvolvedor), utilizando bibliotecas oficiais da Microsoft e padrões de codificação limpa (Clean Code).

Abstração de API: Construção de módulos independentes para cada serviço Azure, garantindo que a lógica de negócio da Kognos seja separada da infraestrutura de nuvem.

Segurança de Segredos: Implementação rigorosa de variáveis de ambiente para evitar o vazamento de chaves de subscrição em repositórios públicos.

3. Requisitos Funcionais de Engenharia
RF05: Engine de Extração de Dados (PDF Parsing)
Descrição: Implementação de rotina para leitura de manuais em formato PDF.

Instrução: O sistema deve extrair o texto de manuais técnicos complexos usando a biblioteca PyMuPDF, tratando caracteres especiais e quebras de linha que possam confundir a tradução.

RF06: Workflow de Tradução e Inteligência
Ingestão: Monitoramento da pasta samples/input/.

Processamento: Envio do conteúdo extraído para o Azure AI Translator.

Inteligência: O texto traduzido serve de base para o Azure OpenAI, que atua como um motor de busca semântica para o técnico.

RF07: Comentários e Documentação Técnica
Instrução: O código deve conter comentários explicativos em Português e Inglês, focados na lógica do pipeline e na configuração dos endpoints da Azure.

4. Estrutura do Repositório (Organização Profissional)
Plaintext
├── src/
│   ├── app.py             # Lógica principal de orquestração
│   ├── azure_config.py    # Módulo de configuração e credenciais
│   └── utils.py           # Funções auxiliares de leitura de PDF
├── samples/
│   ├── input/             # Documentos originais (Alemão/Chinês/Inglês)
│   └── output/            # Manuais traduzidos e diagnósticos
├── .env.example           # Modelo de variáveis de ambiente
├── requirements.txt       # Dependências do projeto
└── README.md              # Documentação Bilíngue (PT/EN)
5. Instruções para a Equipe de Avaliação (DIO)
Ao revisar este repositório, a equipe deve validar:

A correta estruturação do pipeline de dados.

O domínio do desenvolvedor sobre as APIs de Cognitive Services da Microsoft.

A capacidade de estruturar uma solução que resolve uma dor real da indústria 4.0.
