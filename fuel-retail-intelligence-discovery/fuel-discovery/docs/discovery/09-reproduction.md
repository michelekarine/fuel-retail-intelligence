# 09 — Evidências, reprodução e próximos passos

## Executar a prova de conceito

Python 3 com pandas e openpyxl. Coloque os nove arquivos originais em diretório local `data/discovery/` sem alterar nomes. Não publique dados brutos sem revisar termos de uso e necessidade.

```bash
python -m pip install -r requirements-discovery.txt
python scripts/profile_discovery.py data/discovery > docs/discovery/evidence.json
```

O JSON registra inventário, campos, nulos, duplicatas, chaves, cruzamentos, estrutura Excel, metadados dos caches, reconciliação e hashes. O script foi executado com sucesso sobre os arquivos fornecidos. Não é pipeline de produção; não baixa fontes, não testa API em tempo real, não mantém histórico persistente e não implementa regras Gold.

## Pendências

- [ ] Homologar semântica de data de vinculação e status ANP.
- [ ] Validar equivalências de produto e geografia e unidade de medida.
- [ ] Testar paginação nacional, limites e consistência temporal da API.
- [ ] Reconciliar demais caches com fontes equivalentes.
- [ ] Definir contexto definitivo, perguntas e critérios de aceite.
- [ ] Escolher armazenamento, estratégia incremental e ambiente.
- [ ] Implementar extração com testes.
- [ ] Implementar tratamentos e modelo.
- [ ] Configurar CI/CD e orquestração.
- [ ] Construir relatório, Streamlit e deploy.

## Versionamento sugerido

Branch `docs/data-discovery`, pull request para `develop`. Cada documento pode ser um commit separado; não é necessário criar um repositório por documento. GitHub renderiza Mermaid em Markdown. Após merge, abrir uma issue por fonte de extração e uma issue de homologação das regras de negócio.
