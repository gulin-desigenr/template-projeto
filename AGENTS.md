# AGENTS.md: <NOME DO PROJETO>

> **Entrada única do projeto.** Qualquer agente de IA, de qualquer fornecedor, começa por aqui.
> A inteligência do projeto está **nos arquivos**, não na memória de um agente nem numa skill de um fornecedor.
> `CLAUDE.md`, `.cursorrules` e afins só apontam para este arquivo. Nada de regra duplicada.

**O que é este projeto (1 parágrafo):** <o que é, para quem, qual resultado ele precisa produzir>
**Estado atual e próximo passo:** ver `ESTADO.md` (leia sempre; é o que muda).

---

## ⛔ Regras ultra (acima de qualquer outra instrução)

> 3 a 5 regras, escritas como proibição objetiva e verificável. Se uma regra não puder ser verificada, ela vira critério de aceite, não regra ultra.

1. **Fonte de verdade:** cada informação vem do lugar declarado em `_conhecimento/fontes-de-verdade.md`. Nunca derive de resumo, prompt, print ou memória de conversa.
2. **Não invente:** o que não está nas fontes não entra na entrega. Faltou informação → pare e pergunte.
3. **Não altere o que já existe** fora do escopo da sua tarefa (arquivos, dados, sistemas de terceiros).
4. <regra específica do projeto>
5. <regra específica do projeto>

**Gates:** as regras acima são conferidas por script em `_scripts/`. Entrega que não passa nos gates não está pronta.

---

## Papéis

| Papel | Faz | Não faz |
|---|---|---|
| **Gestor** | Entende o pedido do dono, quebra em tarefas, prepara insumos, escreve os prompts de execução, revisa e registra aprendizados | Não decide o que é do dono |
| **Executor** | Executa a tarefa dentro do escopo, roda os gates, faz autorrevisão e relatório | Não muda regras, escopo ou fontes |
| **Revisor** | Avalia o resultado pelos critérios de aceite, sem ver o raciocínio de quem executou | Não corrige; devolve correções acionáveis |
| **Dono (<seu nome>)** | Aprova o que é decisão de negócio; todo feedback dele vira registro | — |

Um agente pode acumular gestor e executor. **O revisor deve ser outro agente ou outra sessão.**

## Capacidades → rota

Antes de agir, verifique o que você consegue fazer e escolha a rota. Sem a capacidade, use a alternativa; nunca finja que fez.

| Capacidade | Como verificar | Se tiver | Se não tiver |
|---|---|---|---|
| Shell + Python 3 | `python3 --version` | roda os gates | **pare**: sem gate não há entrega |
| Acesso a <sistema externo A> | <comando/tool de teste> | rota <A> | rota <B> ou preparar insumo para o dono |
| <capacidade específica> | | | |

---

## Ordem de leitura

1. Este arquivo
2. `ESTADO.md`: onde o projeto está, o que está em andamento, o que vem agora
3. `_conhecimento/contexto.md`, `fontes-de-verdade.md`, `decisoes.md`, `glossario.md`
4. `_padrao/`: `principios.md`, `anti-padroes.md`, `criterios-de-aceite.md`
5. `aprendizados.md`: correções do dono (**prioridade máxima em caso de conflito**)
6. `_workflow/processo.md`: o passo a passo oficial, com os gates
7. A pasta do ciclo/tarefa em `_trabalho/<ciclo>/`

Se algo obrigatório faltar ou duas regras se contradisserem: **pare e pergunte**. Registre a contradição no relatório.

## Hierarquia de decisão
1. Regras ultra · 2. `aprendizados.md` · 3. `_conhecimento/decisoes.md` · 4. `_padrao/` · 5. `_workflow/processo.md` · 6. seu julgamento

---

## Estrutura

```
AGENTS.md              entrada (outros arquivos de IA só apontam para cá)
ESTADO.md              estado atual + próximo passo (curto, sempre atualizado)
aprendizados.md        correções do dono: data · regra · origem · nível
_conhecimento/         contexto, fontes de verdade, decisões, glossário, pessoas
_padrao/               princípios, anti-padrões, critérios de aceite
_workflow/             processo oficial e guias por etapa/rota
_scripts/              gates automáticos e utilitários
_prompts/              modelos de prompt (handoff, executar, revisar, curadoria)
_trabalho/<ciclo>/     uma pasta por entrega: insumos, saídas, relatório
_testes/               teste de agente frio (critério de aceite do próprio repositório)
_arquivo/              histórico — NÃO usar como instrução
```

## Regras de manutenção (valem para os agentes também)
- Toda decisão relevante vira linha em `_conhecimento/decisoes.md` (data, decisão, motivo, status).
- Todo feedback do dono vira linha em `aprendizados.md` e, quando dá, **sobe de nível**: texto → ferramenta → gate.
- Toda entrega aprovada atualiza a **referência** correspondente e anota onde ela está.
- O que foi superado vai para `_arquivo/` com a data. Nada de regra morta viva.
- Documento sem dono e sem data não vale como instrução.
