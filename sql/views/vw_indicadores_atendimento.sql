CREATE OR REPLACE VIEW
  `lab-dados-cruzb-260714.central_servicos.vw_indicadores_atendimento`
AS
SELECT
  aplicacao,
  grupo_atribuicao,
  COUNT(*) AS total_chamados,
  COUNTIF(status = 'Fechado') AS chamados_fechados,
  COUNTIF(status != 'Fechado' OR status IS NULL) AS chamados_em_aberto,
  COUNTIF(atendimento_acima_90_minutos) AS chamados_acima_90_minutos,
  ROUND(AVG(tempo_atendimento_minutos), 2) AS tempo_medio_atendimento_minutos,
  ROUND(AVG(satisfacao), 2) AS satisfacao_media
FROM
  `lab-dados-cruzb-260714.central_servicos.chamados_tratados`
GROUP BY
  aplicacao,
  grupo_atribuicao;
