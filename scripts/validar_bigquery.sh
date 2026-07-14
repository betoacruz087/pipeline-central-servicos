#!/usr/bin/env bash

set -euo pipefail

PROJETO="lab-dados-cruzb-260714"
REGIAO="southamerica-east1"

echo "1/2 - Aplicando view analitica..."

bq query \
  --project_id="${PROJETO}" \
  --location="${REGIAO}" \
  --use_legacy_sql=false \
  < sql/views/vw_indicadores_atendimento.sql

echo "2/2 - Executando validacoes SQL..."

bq query \
  --project_id="${PROJETO}" \
  --location="${REGIAO}" \
  --use_legacy_sql=false \
  < sql/tests/test_vw_indicadores_atendimento.sql

echo "Camada SQL validada com sucesso."
