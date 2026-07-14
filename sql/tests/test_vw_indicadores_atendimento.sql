ASSERT (
  SELECT COUNT(*) = 4
  FROM `lab-dados-cruzb-260714.central_servicos.vw_indicadores_atendimento`
) AS 'A view deve possuir quatro combinacoes de aplicacao e grupo';

ASSERT (
  SELECT SUM(total_chamados) = 5
  FROM `lab-dados-cruzb-260714.central_servicos.vw_indicadores_atendimento`
) AS 'O total consolidado deve ser cinco chamados';

ASSERT (
  SELECT SUM(chamados_fechados) = 4
  FROM `lab-dados-cruzb-260714.central_servicos.vw_indicadores_atendimento`
) AS 'Devem existir quatro chamados fechados';

ASSERT (
  SELECT SUM(chamados_em_aberto) = 1
  FROM `lab-dados-cruzb-260714.central_servicos.vw_indicadores_atendimento`
) AS 'Deve existir um chamado em aberto';

ASSERT (
  SELECT SUM(chamados_acima_90_minutos) = 2
  FROM `lab-dados-cruzb-260714.central_servicos.vw_indicadores_atendimento`
) AS 'Devem existir dois chamados acima de 90 minutos';

ASSERT (
  SELECT COUNTIF(
    aplicacao = 'Power BI'
    AND grupo_atribuicao = 'N2-APLICNEG'
    AND total_chamados = 2
    AND ABS(tempo_medio_atendimento_minutos - 270.0) < 0.001
  ) = 1
  FROM `lab-dados-cruzb-260714.central_servicos.vw_indicadores_atendimento`
) AS 'Os indicadores do Power BI devem permanecer corretos';

SELECT
  'Validacoes SQL concluidas com sucesso' AS resultado;
