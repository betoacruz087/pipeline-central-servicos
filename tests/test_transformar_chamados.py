"""Testes das transformações aplicadas aos chamados."""

import pandas as pd

from src.transform.transformar_chamados import transformar_chamados


def test_calcula_tempo_e_identifica_atendimento_acima_de_90_minutos() -> None:
    """Valida o cálculo da duração e a regra de mais de 90 minutos."""

    dados = pd.DataFrame(
        {
            "numero_chamado": ["inc001", "inc002", "inc003"],
            "aplicacao": ["Sistema A", "Sistema B", "Sistema C"],
            "grupo_atribuicao": ["n1", "n2", "n3"],
            "data_abertura": [
                "2026-07-01 08:00:00",
                "2026-07-01 08:00:00",
                "2026-07-01 08:00:00",
            ],
            "data_encerramento": [
                "2026-07-01 09:30:00",
                "2026-07-01 10:00:00",
                None,
            ],
            "status": ["Fechado", "Fechado", "Em andamento"],
            "satisfacao": [5, 4, None],
        }
    )

    resultado = transformar_chamados(dados)

    assert resultado.loc[0, "numero_chamado"] == "INC001"
    assert resultado.loc[0, "tempo_atendimento_minutos"] == 90
    assert not bool(resultado.loc[0, "atendimento_acima_90_minutos"])

    assert resultado.loc[1, "tempo_atendimento_minutos"] == 120
    assert bool(resultado.loc[1, "atendimento_acima_90_minutos"])

    assert pd.isna(resultado.loc[2, "tempo_atendimento_minutos"])
    assert not bool(resultado.loc[2, "atendimento_acima_90_minutos"])
