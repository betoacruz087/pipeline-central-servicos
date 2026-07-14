"""Funções responsáveis por carregar dados no Google BigQuery."""

import pandas as pd
from google.cloud import bigquery


SCHEMA_CHAMADOS = [
    bigquery.SchemaField("numero_chamado", "STRING"),
    bigquery.SchemaField("aplicacao", "STRING"),
    bigquery.SchemaField("grupo_atribuicao", "STRING"),
    bigquery.SchemaField("data_abertura", "TIMESTAMP"),
    bigquery.SchemaField("data_encerramento", "TIMESTAMP"),
    bigquery.SchemaField("status", "STRING"),
    bigquery.SchemaField("satisfacao", "FLOAT"),
    bigquery.SchemaField("tempo_atendimento_minutos", "FLOAT"),
    bigquery.SchemaField("atendimento_acima_90_minutos", "BOOLEAN"),
]


def carregar_dataframe_no_bigquery(
    dados: pd.DataFrame,
    project_id: str,
    dataset_id: str,
    table_id: str,
    location: str,
) -> tuple[str, int]:
    """Substitui a tabela de destino pelos dados recebidos."""

    if dados.empty:
        raise ValueError("O DataFrame está vazio e não pode ser carregado.")

    destino = f"{project_id}.{dataset_id}.{table_id}"

    cliente = bigquery.Client(
        project=project_id,
        location=location,
    )

    configuracao = bigquery.LoadJobConfig(
        schema=SCHEMA_CHAMADOS,
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
    )

    tarefa = cliente.load_table_from_dataframe(
        dados,
        destino,
        job_config=configuracao,
        location=location,
    )

    tarefa.result()

    tabela = cliente.get_table(destino)

    return destino, tabela.num_rows
