# 02 — Inventário de fontes

Snapshot de trabalho recebido em 12/12/2026; a data de captura não implica que todos os arquivos tenham sido publicados nesse dia.

| ID | Fonte | Formato | Registros | Granularidade |
|---|---|---|---:|---|
| F01 | ANP preços jan/2026 | CSV | 45.234 | CNPJ, produto, data de coleta |
| F01 | ANP preços fev/2026 | CSV | 44.931 | CNPJ, produto, data de coleta |
| F02 | ANP vendas | XLSX | 12.501 registros de cache | Diversas, meses em colunas |
| F02-R | ANP vendas histórico | CSV | 95.472 | UF, produto, ano, mês |
| F03 | ANP API São Paulo capital | JSON | 1.526 | Estabelecimento por snapshot |
| F03-R | ANP cadastro nacional | CSV | 45.887 | Estabelecimento por snapshot |
| F04 | BCB dólar SGS 1 | CSV | 236 | Dia útil |
| F04 | BCB IPCA SGS 433 | CSV | 11 | Mês |
| F04 | BCB Selic SGS 11 | CSV | 236 | Dia útil |

## Referências oficiais

- [Preços ANP 2026](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/shpc/dsan/2026/)
- [Excel de vendas](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-estatisticos/de/vdpb/vendas-combustiveis-m3.xls/@@download/file)
- [Catálogo de vendas](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/vendas-de-derivados-de-petroleo-e-biocombustiveis)
- [Swagger ANP](https://revendedoresapi.anp.gov.br/swagger/index.html)
- [Cadastro CSV](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-dados-cadastrais-dos-revendedores-varejistas-de-combustiveis-automotivos/dados-cadastrais-revendedores-varejistas-combustiveis-automoveis.csv)
- [Banco Central](https://dadosabertos.bcb.gov.br/)

F01 tem arquivos mensais; F02 possui dados mensais; F03 é snapshot e F04 possui frequências distintas. Frequência de publicação e SLA de atualização ainda devem ser monitorados, não presumidos. Os hashes SHA-256 dos nove arquivos estão em `evidence.json`.

```mermaid
flowchart LR
 A[ANP preços CSV] --> R[Bronze]
 B[ANP Excel e CSV de vendas] --> R
 C[ANP API e cadastro CSV] --> R
 D[BCB séries temporais] --> R
```
