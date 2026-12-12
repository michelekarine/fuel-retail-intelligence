# 06 — Relacionamentos e reconciliação

## Cadastro API x CSV

Filtrar CSV por UF SP e município SAO PAULO; cruzar CNPJ textual com cardinalidade 1:1. 1.524 correspondências de 1.526 da API (99,87%); dois somente na API e um somente no CSV. Entre correspondências, zero diferenças em código SIMP, autorização, CEP, data de vinculação e distribuidora/bandeira. Divergências de cobertura podem decorrer de atualização, ainda sem causa comprovada. Não inativar automaticamente.

## Preços x cadastro

Normalizar CNPJ, executar LEFT JOIN muitos-para-um. Dos 6.585 CNPJs históricos, 6.211 encontrados (94,32%); 374 sem correspondência. 85.536 das 90.165 linhas encontram cadastro; 4.629 seriam perdidas em INNER JOIN. Preservar preço com cadastro ausente.

## Histórico de bandeira

Normalizar BRANCA para BANDEIRA BRANCA. Agrupar por CNPJ e contar bandeiras distintas: 48 CNPJs com mais de uma classificação; zero conflitos no mesmo CNPJ/dia. Comparar com snapshot atual: 4.616 linhas de preço com bandeira diferente; 5.076 com data de vinculação atual posterior à coleta. Estes números não são contagens de mudanças efetivas.

```mermaid
flowchart LR
 P[Preço observado / CNPJ + produto + dia] -->|N:1 snapshot| C[Cadastro / CNPJ]
 C -->|1:N| I[Infraestrutura por produto]
 P --> A[Agregação UF + família + mês]
 V[Vendas UF + produto + mês] --> A
 B[BCB série + data] --> M[Indicadores mensais]
 M --> A
```

## Equivalências candidatas

| Preços | API | Família de volume |
|---|---|---|
| GASOLINA | GASOLINA C COMUM | GASOLINA C |
| GASOLINA ADITIVADA | GASOLINA C COMUM ADITIVADA | GASOLINA C |
| ETANOL | ETANOL HIDRATADO COMUM | ETANOL HIDRATADO |

Validar semântica antes de homologar; categorias mais amplas não podem ser desagregadas artificialmente. Cruzar volumes e preços somente após harmonização de período, UF e família; não atribuir volume estadual a um posto ou bandeira. Dimensão geográfica deve converter siglas e nomes oficiais.
