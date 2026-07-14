"""Executa o pipeline e carrega o resultado no Google BigQuery."""

import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv

from src.load.carregar_bigquery import carregar_dataframe_no_bigquery
from src.transform.transformar_chamados import transformar_chamados


PASTA_PROJETO = Path(__file__).resolve().parents[1]
ARQUIVO_ENTRADA = PASTA_PROJETO / "data" / "raw" / "chamados.csv"


def obter_configuracao(nome: str) -> str:
    """Obtém uma configuração obrigatória do arquivo .env."""

    valor = os.getenv(nome)

    if not valor:
        raise ValueError(f"Configuração obrigatória não encontrada: {nome}")

    return valor


def executar_pipeline() -> None:
    """Transforma os chamados e envia o resultado ao BigQuery."""

    load_dotenv(PASTA_PROJETO / ".env")

    if not ARQUIVO_ENTRADA.exists():
        raise FileNotFoundError(
            f"Arquivo de entrada não encontrado: {ARQUIVO_ENTRADA}"
        )

    project_id = obter_configuracao("GCP_PROJECT_ID")
    dataset_id = obter_configuracao("BQ_DATASET_ID")
    table_id = obter_configuracao("BQ_TABLE_ID")
    location = obter_configuracao("BQ_LOCATION")

    dados_brutos = pd.read_csv(ARQUIVO_ENTRADA)
    dados_tratados = transformar_chamados(dados_brutos)

    destino, quantidade = carregar_dataframe_no_bigquery(
        dados=dados_tratados,
        project_id=project_id,
        dataset_id=dataset_id,
        table_id=table_id,
        location=location,
    )

    print("Pipeline BigQuery executado com sucesso.")
    print(f"Chamados processados: {len(dados_tratados)}")
    print(f"Tabela atualizada: {destino}")
    print(f"Linhas gravadas no BigQuery: {quantidade}")


if __name__ == "__main__":
    executar_pipeline()
