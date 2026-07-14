"""Executa localmente a primeira versão do pipeline de chamados."""

from pathlib import Path

import pandas as pd

from src.transform.transformar_chamados import transformar_chamados


PASTA_PROJETO = Path(__file__).resolve().parents[1]
ARQUIVO_ENTRADA = PASTA_PROJETO / "data" / "raw" / "chamados.csv"
ARQUIVO_SAIDA = (
    PASTA_PROJETO / "data" / "processed" / "chamados_tratados.csv"
)


def executar_pipeline() -> None:
    """Lê os dados brutos, aplica as transformações e grava o resultado."""

    if not ARQUIVO_ENTRADA.exists():
        raise FileNotFoundError(
            f"Arquivo de entrada não encontrado: {ARQUIVO_ENTRADA}"
        )

    dados_brutos = pd.read_csv(ARQUIVO_ENTRADA)

    dados_tratados = transformar_chamados(dados_brutos)

    ARQUIVO_SAIDA.parent.mkdir(parents=True, exist_ok=True)

    dados_tratados.to_csv(
        ARQUIVO_SAIDA,
        index=False,
        date_format="%Y-%m-%d %H:%M:%S",
    )

    total = len(dados_tratados)
    fechados = dados_tratados["data_encerramento"].notna().sum()
    acima_90 = dados_tratados["atendimento_acima_90_minutos"].sum()

    print("Pipeline executado com sucesso.")
    print(f"Chamados processados: {total}")
    print(f"Chamados encerrados: {fechados}")
    print(f"Atendimentos acima de 90 minutos: {acima_90}")
    print(f"Arquivo gerado: {ARQUIVO_SAIDA}")


if __name__ == "__main__":
    executar_pipeline()
