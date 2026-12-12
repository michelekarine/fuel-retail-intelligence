# 08 — Indicadores e regras candidatas

| Indicador | Definição proposta | Limitação |
|---|---|---|
| Preço médio | soma dos preços válidos / número de observações | Não ponderado por vendas |
| Dispersão | mínimo, máximo e desvio padrão por grupo | Amostra de pesquisa, não censo |
| Competitividade | preço da bandeira menos média regional comparável | Fixar produto e período |
| Volume mensal | soma de m³ no recorte não sobreposto | Não por posto/bandeira |
| Variação mensal | (atual/anterior - 1) × 100 | Nulo se denominador zero/ausente |
| Participação cadastral | CNPJs distintos da bandeira / total do recorte | Não market share de vendas |
| Mudanças observadas | transições consecutivas de bandeira por CNPJ | Data real pode ser desconhecida |
| Tancagem | soma das capacidades comparáveis | Snapshot; não equivale a vendas |
| Bicos | soma por produto no snapshot | Não interpretar zero automaticamente como erro |
| Dólar médio | média das observações diárias disponíveis no mês | Dias úteis |
| IPCA | taxa mensal publicada | Não somar meses para inflação acumulada |
| Selic acumulada | [produto(1 + taxa_diária/100) - 1] × 100 | Exigir cobertura do período |
| Cobertura cadastral | CNPJs de preços encontrados / CNPJs de preços | Snapshot atual |
| Qualidade | contagem de falhas por regra e denominador explícito | Não esconder exceções |

## Regras de negócio e qualidade (propostas)

| ID | Regra |
|---|---|
| RN01 | Preservar CNPJ como texto e validar formato e dígitos verificadores; segregar anomalias. |
| RN02 | Manter bandeira observada na coleta, sem sobrescrever pelo cadastro atual. |
| RN03 | Permitir retorno a bandeira anterior e historizar mudanças. |
| RN04 | Distinguir data efetiva, data observada e data de ingestão. |
| RN05 | Não confundir versão corrente com posto ativo. |
| RN06 | Não descartar fatos sem dimensão correspondente. |
| RN07 | Não tratar ausência de volume como zero ou somar totais com meses. |
| RN08 | Não somar recortes sobrepostos dos caches. |
| RN09 | Normalizar geografia, produto e unidades antes de agregar. |
| RN10 | Garantir idempotência por fonte/arquivo e hash, com linhagem. |
| RN11 | Não inferir conveniência, lucro ou volume individual inexistentes. |
| RN12 | Registrar duplicatas e conflitos; não resolver divergência silenciosamente. |

Os indicadores acima são especificações iniciais, não resultados de dashboards já construídos. Definições, pesos e tratamento de exceções serão homologados antes da implementação.
