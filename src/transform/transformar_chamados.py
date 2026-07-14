"""Transformações aplicadas aos chamados da Central de Serviços."""

import pandas as pd


COLUNAS_OBRIGATORIAS = {
    "numero_chamado",
    "aplicacao",
    "grupo_atribuicao",
    "data_abertura",
    "data_encerramento",
    "status",
    "satisfacao",
}


def transformar_chamados(dados: pd.DataFrame) -> pd.DataFrame:
    """Limpa os dados e calcula indicadores básicos dos chamados."""

    colunas_ausentes = COLUNAS_OBRIGATORIAS.difference(dados.columns)

    if colunas_ausentes:
        nomes = ", ".join(sorted(colunas_ausentes))
        raise ValueError(f"Colunas obrigatórias ausentes: {nomes}")

    resultado = dados.copy()

    resultado["numero_chamado"] = (
        resultado["numero_chamado"].astype("string").str.strip().str.upper()
    )

    resultado["aplicacao"] = resultado["aplicacao"].astype("string").str.strip()

    resultado["grupo_atribuicao"] = (
        resultado["grupo_atribuicao"].astype("string").str.strip().str.upper()
    )

    resultado["status"] = resultado["status"].astype("string").str.strip()

    resultado["data_abertura"] = pd.to_datetime(
        resultado["data_abertura"],
        errors="coerce",
    )

    resultado["data_encerramento"] = pd.to_datetime(
        resultado["data_encerramento"],
        errors="coerce",
    )

    resultado["satisfacao"] = pd.to_numeric(
        resultado["satisfacao"],
        errors="coerce",
    )

    duracao = resultado["data_encerramento"] - resultado["data_abertura"]

    resultado["tempo_atendimento_minutos"] = duracao.dt.total_seconds() / 60

    resultado["atendimento_acima_90_minutos"] = (
        resultado["tempo_atendimento_minutos"] > 90
    )

    return resultado
