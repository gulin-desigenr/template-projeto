# Critérios de aceite

> A régua da entrega. O revisor usa só isto. Se um critério não puder ser julgado por outra pessoa sem contexto, reescreva.

## Pré-requisito: gates
Antes de qualquer nota, os gates precisam estar ✓. Gate reprovado = entrega reprovada, sem nota.

| Gate | Comando | O que barra |
|---|---|---|
| Estrutura | `python3 _scripts/check_estrutura.py .` | arquivos/seções obrigatórias faltando ou sem data |
| Referências | `python3 _scripts/check_referencias.py .` | caminho citado que não existe |
| Frescor | `python3 _scripts/check_frescor.py .` | derivado mais velho que a fonte |
| <gate do projeto> | | |

## Rubrica (0–2 por critério; aprovação ≥ <X>/<Y> e nenhum critério 0)
| # | Critério | 0 | 1 | 2 |
|---|---|---|---|---|
| 1 | Resolve o pedido | não resolve | resolve em parte | resolve por inteiro |
| 2 | Fiel às fontes | inventou | pequenos desvios | 100% rastreável |
| 3 | Dentro do escopo | saiu do escopo | ficou no limite | exato |
| 4 | Qualidade <do domínio> | | | |
| 5 | Pronto para uso pelo destinatário | precisa refazer | precisa ajustar | usável como está |
| 6 | Registro (relatório, decisões, aprendizados) | ausente | incompleto | completo |

## Formato da resposta do revisor
```
<entrega> | nota: X/Y | APROVADO / REPROVADO
Críticos (0): ...
Correções (ordem de impacto):
1. [o que] → [como corrigir, concreto]
```
