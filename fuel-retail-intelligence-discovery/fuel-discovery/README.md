# Fuel Retail Intelligence

Projeto independente de engenharia de dados e inteligência de mercado do varejo de combustíveis brasileiro, utilizando exclusivamente dados públicos da ANP e do Banco Central.

**Status:** Data Discovery — versão 0.1, 12/12/2026. Não há pipeline de produção ou dashboard publicado ainda.

## Documentação

| Documento | Conteúdo |
|---|---|
| [01 — Contexto e escopo](docs/discovery/01-context.md) | Motivação, perguntas e limites |
| [02 — Inventário de fontes](docs/discovery/02-sources.md) | Origem, granularidade e cobertura |
| [03 — Análise de preços e economia](docs/discovery/03-profiling.md) | Perfil, qualidade e metodologia |
| [04 — Engenharia reversa do Excel](docs/discovery/04-pivot-caches.md) | Extração e reconciliação |
| [05 — API e cadastro](docs/discovery/05-stations.md) | JSON, chaves e infraestrutura |
| [06 — Relacionamentos](docs/discovery/06-relationships.md) | Cruzamentos, cardinalidade e histórico |
| [07 — Modelo e arquitetura](docs/discovery/07-model.md) | Diagramas, SCD2 e agregações |
| [08 — Indicadores e regras](docs/discovery/08-metrics.md) | Definições candidatas e critérios |
| [09 — Reprodução e próximos passos](docs/discovery/09-reproduction.md) | Evidências, execução e backlog |

Os números são reproduzíveis pelo [script de Discovery](scripts/profile_discovery.py) e registrados em [evidence.json](docs/discovery/evidence.json). Os arquivos originais não são distribuídos neste repositório.

Autora: [Michele Karine](https://www.linkedin.com/in/michele-karine/).
