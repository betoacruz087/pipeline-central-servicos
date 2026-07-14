# Pipeline Central de Serviços

[![CI do Pipeline](https://github.com/betoacruz087/pipeline-central-servicos/actions/workflows/ci.yml/badge.svg)](https://github.com/betoacruz087/pipeline-central-servicos/actions/workflows/ci.yml)

Pipeline de dados desenvolvido para processar chamados de uma Central de Serviços, aplicar regras de tratamento, carregar os resultados no Google BigQuery e disponibilizar indicadores analíticos validados automaticamente.

O projeto demonstra, de forma prática, o uso integrado de Python, Pandas, SQL, BigQuery, Docker, testes automatizados e CI/CD.

## Objetivo

Transformar dados brutos de chamados em informações confiáveis para análise operacional.

O pipeline:

- lê chamados em formato CSV;
- padroniza campos e tipos de dados;
- calcula o tempo de atendimento;
- identifica atendimentos acima de 90 minutos;
- carrega os dados tratados no BigQuery;
- cria uma view de indicadores;
- executa testes Python e validações SQL;
- valida a aplicação em um container Docker;
- executa integração contínua com GitHub Actions.

## Arquitetura

```mermaid
flowchart LR
    A[CSV de chamados] --> B[Python e Pandas]
    B --> C[Transformação dos dados]
    C --> D[CSV processado]
    C --> E[Tabela no BigQuery]
    E --> F[View analítica SQL]
    F --> G[Indicadores de atendimento]
    F --> H[Validações com ASSERT]

    I[GitHub Actions] --> J[Testes com pytest]
    I --> K[Build da imagem Docker]
    I --> L[Validação do container]
```

## Tecnologias

| Tecnologia | Utilização |
|---|---|
| Python 3.14 | Desenvolvimento do pipeline |
| Pandas | Leitura e transformação dos dados |
| PyArrow | Integração de DataFrames com BigQuery |
| Google BigQuery | Armazenamento e consultas analíticas |
| GoogleSQL | Views e validações de qualidade |
| Pytest | Testes automatizados das transformações |
| Docker | Padronização do ambiente de execução |
| Docker Compose | Simplificação da execução em container |
| Git e GitHub | Versionamento e publicação do projeto |
| GitHub Actions | Integração contínua |
| Azure Pipelines | Exemplo adicional de configuração CI |

## Estrutura do projeto

```text
pipeline-central-servicos/
├── .github/
│   └── workflows/
│       └── ci.yml
├── data/
│   ├── raw/
│   └── processed/
├── scripts/
│   ├── executar_pipeline_local.py
│   ├── executar_pipeline_bigquery.py
│   └── validar_bigquery.sh
├── sql/
│   ├── tests/
│   │   └── test_vw_indicadores_atendimento.sql
│   └── views/
│       └── vw_indicadores_atendimento.sql
├── src/
│   ├── load/
│   │   └── carregar_bigquery.py
│   └── transform/
│       └── transformar_chamados.py
├── tests/
│   └── test_transformar_chamados.py
├── .dockerignore
├── .env.example
├── azure-pipelines.yml
├── compose.yaml
├── Dockerfile
├── requirements.txt
└── README.md
```

## Regras aplicadas

Entre as transformações realizadas pelo pipeline estão:

- padronização do número do chamado em letras maiúsculas;
- conversão das datas para formato de data e hora;
- cálculo da diferença entre abertura e encerramento;
- manutenção de valores nulos para chamados ainda em andamento;
- identificação de atendimentos com duração superior a 90 minutos.

Um atendimento com exatamente 90 minutos não é classificado como acima de 90 minutos.

## Configuração local

Crie e ative o ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

Crie o arquivo local de configuração:

```bash
cp .env.example .env
```

Preencha o `.env` com os dados do seu projeto:

```env
GCP_PROJECT_ID=seu-projeto-gcp
BQ_DATASET_ID=central_servicos
BQ_TABLE_ID=chamados_tratados
BQ_LOCATION=southamerica-east1
```

O arquivo `.env` não é versionado.

## Executar o pipeline local

```bash
python -m scripts.executar_pipeline_local
```

O arquivo tratado será gerado em:

```text
data/processed/chamados_tratados.csv
```

## Executar os testes Python

```bash
python -m pytest -q
```

Os testes verificam regras como:

- cálculo correto do tempo de atendimento;
- classificação de chamados acima de 90 minutos;
- tratamento de chamados sem data de encerramento;
- padronização do número do chamado.

## Executar com BigQuery

A autenticação utiliza Application Default Credentials do Google Cloud.

```bash
gcloud auth application-default login
```

Depois execute:

```bash
python -m scripts.executar_pipeline_bigquery
```

A tabela de destino segue o formato:

```text
projeto.dataset.chamados_tratados
```

## Executar com Docker Compose

Com o Docker Desktop em execução:

```bash
docker compose run --rm pipeline-bigquery
```

O Compose configura automaticamente:

- imagem Docker;
- variáveis do `.env`;
- pasta de dados;
- credenciais locais do Google Cloud em modo somente leitura.

Após a execução:

```bash
docker compose down
```

## Camada analítica SQL

A view `vw_indicadores_atendimento` consolida os dados por aplicação e grupo de atribuição.

Ela apresenta:

- total de chamados;
- chamados fechados;
- chamados em aberto;
- chamados acima de 90 minutos;
- tempo médio de atendimento;
- satisfação média.

Para aplicar a view e validar os indicadores:

```bash
./scripts/validar_bigquery.sh
```

O script interrompe a execução caso qualquer regra de qualidade falhe.

## Integração contínua

O workflow do GitHub Actions é executado automaticamente em:

- novos commits na branch `main`;
- pull requests destinados à branch `main`.

A esteira realiza:

```text
Checkout do código
→ configuração do Python
→ instalação das dependências
→ execução do pytest
→ construção da imagem Docker
→ validação das bibliotecas dentro do container
```

O status atual da esteira pode ser acompanhado pelo selo no início deste README ou pela aba **Actions** do repositório.

## Segurança

O projeto não versiona:

- credenciais do Google Cloud;
- tokens do GitHub;
- arquivo `.env`;
- ambientes virtuais;
- arquivos locais de autenticação.

As credenciais utilizadas pelo container são montadas apenas durante a execução e permanecem fora da imagem Docker.

## Resultado do laboratório

Com os dados de exemplo, o pipeline processou:

```text
Chamados processados: 5
Chamados encerrados: 4
Chamados acima de 90 minutos: 2
Linhas gravadas no BigQuery: 5
```

Esses números representam somente a massa de dados utilizada no laboratório.

## Próximas evoluções

- implementar cargas incrementais com `MERGE`;
- separar camadas raw, staging e analytics;
- adicionar testes para o carregamento no BigQuery;
- criar modelos com Dataform;
- conectar os indicadores ao Looker;
- adicionar monitoramento e alertas da execução;
- publicar uma imagem versionada em um registry.

## Autor

**Roberto Cruz**

Projeto desenvolvido como laboratório prático de engenharia e análise de dados.
