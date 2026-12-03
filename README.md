# TEMPLATE: Inteligência de Projeto

Esqueleto portátil para qualquer projeto em que agentes de IA precisem trabalhar **sem perder o que foi aprendido em sessões anteriores**. Serve para software, serviço, operação, estudo ou projeto pessoal. Não assume fornecedor de IA, nem ferramenta, nem área.

## A ideia
A inteligência do projeto não pode morar no agente nem no chat. Ela mora em arquivos, em camadas:

| Camada | Onde | Muda |
|---|---|---|
| Entrada | `AGENTS.md` | quase nunca |
| Estado | `ESTADO.md` | toda sessão |
| Regras ultra | dentro da entrada | raro |
| Conhecimento do domínio | `_conhecimento/` | quando o projeto aprende algo sobre si |
| Padrão de qualidade | `_padrao/` | devagar |
| Processo | `_workflow/` | quando o jeito de trabalhar muda |
| Ferramentas e gates | `_scripts/` | quando uma regra vira código |
| Trabalho | `_trabalho/<ciclo>/` | sempre |
| Aprendizado | `aprendizados.md` | a cada feedback do dono |

## Como usar
1. No GitHub, clique em **Use this template** (ou clone este repositório e apague a pasta `.git`).
2. Preencha, nesta ordem: `AGENTS.md` (o que é, regras ultra, capacidades), `_conhecimento/contexto.md`, `fontes-de-verdade.md`, `_padrao/criterios-de-aceite.md`, `_workflow/processo.md`.
3. Crie o primeiro ciclo em `_trabalho/` a partir de `_trabalho/_template-ciclo/`.
4. Rode os gates estruturais: `python3 _scripts/check_estrutura.py .` e `python3 _scripts/check_referencias.py .`
5. Mande o handoff (`_prompts/handoff.md`) para o agente que vai executar.
6. Ao fim de cada ciclo: curadoria (`_prompts/curadoria.md`) e **teste de agente frio** (`_testes/README.md`).

## Os 5 princípios
1. **Fonte de verdade declarada** para cada tipo de informação, e a proibição de derivar de resumo, print ou memória.
2. **Papéis e capacidades**, nunca fornecedores. Trocar de agente não pode quebrar o projeto.
3. **Regra importante vira código.** Texto → ferramenta → gate. Erro que se repete tem que subir de nível.
4. **Referência sempre fresca.** Toda aprovação atualiza a referência e anota onde ela está. Referência velha ensina o errado.
5. **Arquivo morto marcado.** `_arquivo/` existe para que histórico não seja confundido com regra.

## Critério de aceite do repositório
Um agente **sem nenhum contexto** recebe uma tarefa nova, lê só os arquivos e chega às decisões que o dono chegaria. Enquanto não chegar, o problema é o registro, não o agente. O teste está em `_testes/`.

## Licença
MIT. Ver `LICENSE`.
