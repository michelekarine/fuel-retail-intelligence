# 07 — Modelo conceitual e arquitetura candidata

## Medallion

```mermaid
flowchart TD
 F[CSV / XLSX / REST] --> B[Bronze: arquivos originais e metadados]
 B --> S[Silver: qualidade, normalização e histórico]
 S --> G[Gold: dimensões, fatos e agregados]
 G --> E[Relatório Excel]
 G --> U[Streamlit]
 CI[GitHub Actions: lint, testes, build] -. valida código .-> S
```

Bronze imutável por execução, com hash e origem. Silver preserva o grão da fonte. Gold orientada ao consumo, reprocessável. Nuvem, armazenamento e banco ainda não selecionados; CI/CD não substitui orquestração de dados.

```mermaid
erDiagram
 ESTABLISHMENT ||--o{ BRAND_HISTORY : has
 ESTABLISHMENT ||--o{ FUEL_PRICE : observed
 ESTABLISHMENT ||--o{ INFRASTRUCTURE : has
 PRODUCT ||--o{ FUEL_PRICE : classifies
 PRODUCT ||--o{ INFRASTRUCTURE : classifies
 PRODUCT_FAMILY ||--o{ PRODUCT : groups
 PRODUCT_FAMILY ||--o{ FUEL_VOLUME : classifies
 GEOGRAPHY ||--o{ FUEL_VOLUME : locates
 CALENDAR ||--o{ FUEL_PRICE : dates
 CALENDAR ||--o{ FUEL_VOLUME : periods
 CALENDAR ||--o{ ECONOMIC_INDICATOR : periods
```

PDV e componente permanecem conceitos de negócio; resolução de identidade física será etapa posterior. As tabelas fato mantêm granularidade própria; não fazer joins fato-a-fato sem agregação compatível.

## Histórico SCD2

Surrogate key `sk_station_brand` como PK. CNPJ como identificador jurídico; `brand_id`, `valid_from`, `valid_to`, `first_observed_at`, `last_observed_at`, `is_current`, `source_system`, `created_at`, `updated_at`. Separar status regulatório de vigência. Preferir intervalos semiabertos [início, fim). A data de vinculação da API é candidata a início efetivo, não homologada.

| SK | CNPJ (fictício) | Bandeira | Início observado | Fim exclusivo | Atual |
|---|---|---|---|---|---|
| 1 | 123… | Ipiranga | 01/01/26 | 01/07/26 | Não |
| 2 | 123… | Shell | 01/07/26 | 01/12/26 | Não |
| 3 | 123… | Ipiranga | 01/12/26 | NULL | Sim |

Chave única candidata (cnpj, brand_id, version_start), em que `version_start` é início técnico conhecido e não necessariamente vigência efetiva. Não usar somente CNPJ+bandeira (retornos são possíveis). Restringir uma versão corrente por estabelecimento/componente e evitar sobreposição temporal. Caso fontes discordem, manter observações brutas e resolver precedência antes de gerar versão canônica. A bandeira da coleta deve ser preservada no fato de preços.

## Agregados candidatos

| Tabela | Grão |
|---|---|
| agg_price_daily | dia, município, produto, bandeira |
| agg_price_monthly | mês, UF, família |
| agg_sales_monthly | mês, UF, família (recorte definido) |
| agg_network_monthly | mês/snapshot, UF, bandeira |
| agg_brand_movements | mês, UF, bandeira |
| agg_infrastructure | snapshot, UF, bandeira, produto |
| agg_economic_monthly | mês |
| mart_market_intelligence | mês, UF, família |

Não construir todos antes de definir perguntas e critérios de aceite. Histórico mensal de rede exige snapshots históricos, indisponíveis atualmente.
