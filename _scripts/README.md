# Gates e utilitários

Gate = regra que virou código. **Entrega que não passa nos gates não está pronta.**
Os três abaixo são genéricos e servem a qualquer projeto. Os gates do domínio você cria aqui também, com a mesma cara: saída curta, `✓`/`✗` e código de saída 1 quando reprova.

| Script | O que garante | Quando rodar |
|---|---|---|
| `check_estrutura.py` | arquivos e seções obrigatórias existem; `ESTADO.md` datado e recente; placeholders sinalizados | antes de qualquer entrega e no fim do ciclo |
| `check_referencias.py` | todo caminho citado nos documentos existe | idem |
| `check_frescor.py` | nenhum derivado mais velho que a sua fonte | sempre que uma fonte mudar |

```bash
python3 _scripts/check_estrutura.py .
python3 _scripts/check_referencias.py .
python3 _scripts/check_frescor.py .
```

## Como criar um gate novo
1. Pegue um erro que já aconteceu **duas vezes** (ou que custou caro uma vez).
2. Escreva a verificação mais burra que o pega. Simples e explicável vale mais que sofisticado.
3. Mensagem de erro que diz **o que corrigir**, não só que falhou.
4. Teste com um caso que deve passar e um que deve falhar.
5. Registre o gate em `_padrao/criterios-de-aceite.md` e marque o aprendizado como nível `gate` em `aprendizados.md`.
