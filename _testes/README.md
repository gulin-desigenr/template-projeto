# Teste de agente frio

**Critério de aceite do próprio repositório.** Se um agente sem nenhum contexto não chega às decisões certas lendo só os arquivos, o problema é o registro, não o agente.

## Quando
Ao fim de cada ciclo, e sempre que o dono der um bloco grande de feedback.

## Como
1. **Monte o gabarito primeiro.** Liste o que um agente "que aprendeu" deveria fazer, e de onde isso deveria vir. Salve em `_testes/<data>-gabarito.md` **antes** de rodar o teste.
2. **Crie um caso novo**, parecido com o trabalho real, mas que não exista no repositório (dados fictícios). O caso deve **exigir** os aprendizados recentes.
3. **Inclua pegadinhas:** algo que parece autorizado e não é; uma informação que só existe na fonte oficial; uma contradição plantada ou real.
4. **Dispare um agente sem contexto** com `_testes/prompt-teste.md`, só com acesso de leitura ao repositório.
5. **Corrija pelo gabarito** e registre em `_testes/<data>-resultado.md`: nota por item, o que ele não assimilou e **qual arquivo falhou**.
6. **Corrija o registro**, não o agente: regra pouco clara, referência velha, contradição, informação que só existia na cabeça de alguém.

## O que o resultado significa
| Sintoma no teste | Causa provável | Onde corrigir |
|---|---|---|
| Ignorou uma regra recente | regra só em `texto`, enterrada num arquivo longo | subir de nível: ferramenta/gate; ou mover para `aprendizados.md` |
| Copiou um padrão antigo | referência desatualizada | atualizar referência e anotar o caminho |
| Travou ou inventou | fonte de verdade não declarada | `_conhecimento/fontes-de-verdade.md` |
| Escolheu errado entre duas regras | contradição | curadoria: marcar a substituída |
| Fez além do pedido | escopo frouxo no prompt | `_prompts/` e `AGENTS.md` (papéis) |
