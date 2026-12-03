# Processo oficial

> Como o trabalho anda neste projeto, com os pontos de parada. Adapte as etapas ao domínio, mas mantenha os **gates** e os **checkpoints do dono**.

```
0. ENTENDER     ler entrada + estado + conhecimento; confirmar escopo
1. PREPARAR     reunir insumos das fontes oficiais; plano da entrega
                ── GATE: insumos conferem com a fonte ──→ dono aprova o plano
2. EXECUTAR     produzir dentro do escopo, em passos pequenos e verificáveis
                ── GATE: checks automáticos do projeto ──
3. REVISAR      autorrevisão pelos critérios + revisor independente
4. ENTREGAR     saída + relatório no formato padrão
5. APRENDER     feedback do dono → aprendizados.md (subindo de nível quando der)
```

## 0. Entender
- Leia na ordem do `AGENTS.md`. Releia `ESTADO.md`.
- Escreva em uma frase o que vai entregar e o que **não** vai tocar. Se não conseguir, falta informação: pergunte.

## 1. Preparar
- Puxe cada insumo da fonte oficial (`_conhecimento/fontes-de-verdade.md`), nunca de cópia.
- Monte o plano em `_trabalho/<ciclo>/README.md`: objetivo, escopo, fora de escopo, etapas, riscos.
- ➡️ **Checkpoint do dono** quando a decisão for de negócio, custo, prazo ou imagem.

## 2. Executar
- Passos pequenos, com verificação a cada passo. Nada de um passo gigante sem conferência.
- Registre decisões em `_conhecimento/decisoes.md` conforme aparecem.
- Rode os gates do projeto antes de considerar qualquer parte pronta.

## 3. Revisar
- Autorrevisão pelos `_padrao/criterios-de-aceite.md` (máx. <N> rodadas).
- Revisor independente: `_prompts/revisar.md`. Quem executou não revisa.

## 4. Entregar
- Saídas em `_trabalho/<ciclo>/saidas/`, nomeadas conforme a convenção do projeto.
- `relatorio.md`: o que foi feito, saída dos gates, o que ficou pendente, dúvidas objetivas, tempo gasto.
- Atualize `ESTADO.md` (obrigatório) e as referências que mudaram.

## 5. Aprender
- Feedback do dono → `aprendizados.md` (regra, origem, nível).
- Erro que uma máquina pegaria → crie/ajuste um gate em `_scripts/`.
- Material superado → `_arquivo/` com data e motivo.
- Ao fim do ciclo: **curadoria** (`_prompts/curadoria.md`) e **teste de agente frio** (`_testes/`).
