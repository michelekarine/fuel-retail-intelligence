# 01 — Contexto e escopo

## Motivação

O mercado de combustíveis possui dados públicos em diferentes formatos e níveis de detalhe. A combinação de levantamentos de preços, volumes de comercialização, cadastro de revendedores e indicadores macroeconômicos exige integração, normalização e controle temporal antes de qualquer análise gerencial.

O projeto simula uma plataforma de inteligência para analistas de uma rede de varejo automotivo, sem utilizar dados internos ou representar uma empresa real. A hipótese de negócio é que uma visão integrada pode apoiar estudos de competitividade regional, cobertura de rede e evolução de demanda.

## Objetivos candidatos

- Comparar preços observados por região, produto e bandeira.
- Entender a evolução do volume comercializado por UF e segmento.
- Caracterizar infraestrutura e presença cadastral das redes.
- Investigar movimentos observados de bandeira e contexto econômico.
- Automatizar extração, tratamento, controle de qualidade e publicação de relatórios.

## Escopo e limitações

A primeira versão contempla somente abastecimento. PDV é um local físico; estabelecimento é a entidade jurídica; componente é uma unidade de negócio (abastecimento, conveniência, serviços). As fontes atuais não permitem confirmar lojas de conveniência, faturamento, lucro, volume por posto nem identificar inequivocamente o PDV físico ao longo de sucessões de CNPJ. Não inferir esses atributos. Market share de volume por bandeira não é calculável com as fontes atuais.

```mermaid
flowchart TD
 PDV[PDV físico — identidade ainda não resolvida] --> E[Estabelecimento jurídico / CNPJ]
 E --> A[Abastecimento — escopo V1]
 PDV -. evolução futura .-> C[Conveniência]
 PDV -. evolução futura .-> S[Serviços]
 A --> P[Produtos e infraestrutura]
 A --> H[Histórico de bandeira]
```

**Status:** contexto proposto a partir do Discovery, não requisitos aprovados por cliente real.
