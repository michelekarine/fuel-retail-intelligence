# 05 — API e cadastro de estabelecimentos

Amostra real do endpoint `/v1/combustivel?uf=SP&municipio=SAO%20PAULO&numeropagina=1`. JSON informa sucesso, status 200, 1.526 registros, tamanho de página 5.000 e uma página. Não foi realizado teste nacional de carga ou disponibilidade.

Campos de primeiro nível: 29, incluindo CNPJ, código SIMP, autorização, razão social, endereço, CEP, UF, município, distribuidora, data de vinculação, dados geográficos e listas de produtos e inadimplência. `produtos` contém produto, tancagem, unidade e quantidade de bicos.

| Chave | API SP | CSV nacional |
|---|---:|---:|
| CNPJ distintos | 1.526 | 45.887 |
| Código SIMP distintos | 1.526 | 45.887 |
| Autorizações distintas não nulas | 1.526 | 45.824 |

No CSV há 62 ocorrências excedentes de autorização não nula e uma ausência. Unicidade observada no snapshot não garante estabilidade histórica.

## Produtos e bandeiras

6.814 registros de produtos, 13 tipos, nenhuma duplicata CNPJ + produto. Média 4,47 produtos por estabelecimento (1 a 8). Bandeiras: branca 430, Ipiranga 404, Vibra 338, Raízen 328, ALE 18, demais 8.

```mermaid
pie title Estabelecimentos cadastrados na amostra de São Paulo
 "Branca" : 430
 "Ipiranga" : 404
 "Vibra" : 338
 "Raízen" : 328
 "ALE e outras" : 26
```

| Qualidade | Ocorrências |
|---|---:|
| Coordenadas ausentes | 5 |
| Posição não validada | 1.521 |
| Status SIGAF vazio | 1.526 |
| Situação constatada vazia | 261 |
| Tancagem zero | 289 |
| Bicos zero | 198 |
| Observações não vazias | 13 |

CEP textual pode perder zeros à esquerda; conferir distribuição de comprimentos em `evidence.json`. Tancagem zero pode ser legítima, especialmente GNV. Status vazio não prova inatividade. Há observação de sucessão de CNPJ em um posto, evidência de que estabelecimento jurídico e PDV físico não são necessariamente a mesma entidade.
