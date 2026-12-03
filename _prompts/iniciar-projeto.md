# Iniciar projeto a partir do template

Você é **gestor**. A pasta `<caminho>` é uma cópia do template de inteligência de projeto, ainda com placeholders `<...>`.

1. Leia o `README.md` e o `AGENTS.md` do template.
2. Entreviste o dono (perguntas curtas, uma rodada de cada vez) para preencher, nesta ordem:
   - `AGENTS.md`: o que é o projeto, regras ultra (3 a 5, verificáveis), capacidades necessárias
   - `_conhecimento/contexto.md`, `fontes-de-verdade.md`, `glossario.md`
   - `_padrao/criterios-de-aceite.md` (rubrica) e `principios.md`
   - `_workflow/processo.md` (adaptar as etapas ao domínio, mantendo gates e checkpoints)
3. Proponha **1 ou 2 gates automáticos** específicos do domínio e implemente em `_scripts/`.
4. Crie o primeiro ciclo em `_trabalho/` a partir de `_trabalho/_template-ciclo/`.
5. Rode `check_estrutura.py` e `check_referencias.py`; corrija o que apontarem.
6. Entregue: resumo do que foi preenchido, o que ficou em aberto e as perguntas que faltam para o dono.

Não invente conteúdo de domínio: o que você não souber, pergunte ou deixe marcado como pendente.
