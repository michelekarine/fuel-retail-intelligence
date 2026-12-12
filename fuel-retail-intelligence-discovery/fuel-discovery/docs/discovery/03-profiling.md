# 03 — Profiling: preços, vendas CSV e economia

## Método

Leitura de CSV com separador ponto e vírgula, tentativa UTF-8 e fallback Latin-1, todas as colunas inicialmente textuais. Contagem de linhas, colunas, nulos, duplicatas exatas e chaves candidatas. CNPJ normalizado removendo caracteres não numéricos; datas interpretadas dia/mês/ano. Valores monetários usam vírgula decimal.

## Preços

| Métrica | Janeiro | Fevereiro |
|---|---:|---:|
| Registros | 45.234 | 44.931 |
| Colunas | 16 | 16 |
| Duplicatas exatas excedentes | 0 | 4 |
| Valor de compra nulo | 45.234 | 44.931 |
| Valor de venda nulo | 0 | 0 |
| Complemento nulo | 35.237 | 35.113 |
| Bairro nulo | 83 | 93 |
| Número da rua nulo | 3 | 3 |

No conjunto: 90.165 linhas, 6.585 CNPJs; 4 excedentes na chave CNPJ + produto + data. Produtos: gasolina 34.315, etanol 28.958, gasolina aditivada 26.892. O nome do arquivo de fevereiro contém erro de digitação; descoberta de arquivos não deve depender de nomes perfeitamente padronizados. Preço de compra indisponível impede calcular margem real.

Campos: região, UF, município, revenda, CNPJ, rua, número, complemento, bairro, CEP, produto, data da coleta, valor de venda, valor de compra, unidade de medida, bandeira.

## Vendas CSV

95.472 linhas, seis campos (ANO, MÊS, GRANDE REGIÃO, UNIDADE DA FEDERAÇÃO, PRODUTO, VENDAS). Sem nulos ou duplicatas exatas; zero duplicatas na chave ano/mês/UF/produto. Cobertura 1990–2026, apesar do nome terminar em 2025; 2.160 linhas de 2026. Oito produtos. Volume em m³; converter para litros somente quando necessário (1 m³ = 1.000 L).

## BCB

| Série | Linhas | Frequência | Unidade |
|---|---:|---|---|
| SGS 1 | 236 | diária útil | BRL por USD |
| SGS 11 | 236 | diária útil | percentual ao dia |
| SGS 433 | 11 | mensal | percentual ao mês |

Campos `data` e `valor`; sem nulos ou duplicatas exatas nos três arquivos. Selic diária não equivale à meta anual. Não preencher fins de semana ou meses indisponíveis automaticamente. A cobertura conjunta com preços é janeiro e fevereiro de 2026; não extrapolar para o ano inteiro.
