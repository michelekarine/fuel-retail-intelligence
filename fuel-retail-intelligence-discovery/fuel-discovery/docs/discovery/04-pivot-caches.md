# 04 — Extração de Excel complexo

## Evidência estrutural

`Plan1` é a única aba física: 702 linhas, 30 colunas, 327 fórmulas, uma região mesclada, cinco linhas ocultas, dez tabelas dinâmicas e dez gráficos. O arquivo possui sete caches internos. Ler células visíveis não recupera necessariamente todas as combinações dos filtros.

```mermaid
flowchart TD
 X[XLSX / ZIP] --> D[pivotCacheDefinition XML]
 X --> R[pivotCacheRecords XML]
 D --> L[Resolver relacionamento no arquivo .rels]
 L --> R
 D --> S[Dicionário sharedItems por campo]
 S --> V[Decodificar índices e valores]
 R --> V
 V --> W[Registros originais wide]
 W --> M[Unpivot dos 12 meses]
 M --> Q[Reconciliação com CSV oficial]
```

O script usa `zipfile`, `ElementTree` e `pandas`. Resolve o arquivo de registros pelo relacionamento XML, em vez de pressupor que seus números coincidem. Elemento `x` indica índice no dicionário, `n` número, `s` texto, `m` ausência. Valida quantidade de campos e registros declarados. Não executa macros nem atualiza vínculos externos. A prova de conceito contempla o layout observado, não todos os possíveis tipos OOXML.

| Cache | Conteúdo | Período | Linhas wide | Meses ausentes |
|---|---|---|---:|---:|
| 1 | Diesel por segmento | 2012–2026 | 1.215 | 162 |
| 2 | Diesel por tipo | 2013–2026 | 1.890 | 270 |
| 3 | GLP por vasilhame | 2007–2026 | 1.080 | 108 |
| 4 | Etanol por segmento | 2012–2026 | 1.215 | 162 |
| 5 | Gasolina C por segmento | 2012–2026 | 1.215 | 162 |
| 6 | Diesel de produtoras (classificação contextual) | 2025–2026 | 54 | 54 |
| 7 | Vendas gerais | 2000–2026 | 5.832 | 432 |
| Total | Recortes não aditivos | | 12.501 | 1.350 |

150.012 combinações mensais potenciais; 148.662 preenchidas. Nenhuma duplicata nos cinco campos dimensionais de cada cache. Não incluir coluna TOTAL no unpivot; preservar nulo e zero separadamente. Os recortes se sobrepõem: nunca somar os sete caches.

## Reconciliação do cache 7

Normalizar nomes de produtos removendo sufixo `(m3)`, converter meses para maiúsculas, fazer unpivot e excluir somente valores ausentes da comparação. Cruzar por ano, mês, UF por extenso e produto, validando cardinalidade 1:1. Converter volumes para números e medir diferença absoluta.

| Resultado | Valor |
|---|---:|
| Valores preenchidos | 69.552 |
| Encontrados no CSV | 69.552 |
| Diferenças acima de 0,001 m³ | 0 |
| Máxima diferença | 0,000498221 m³ |

Cobertura de 100% **do cache 7**, não de todo o CSV (que começa em 1990). Os outros caches ainda não foram reconciliados com bases oficiais específicas. A tolerância é uma decisão de análise, sujeita a aprovação.
