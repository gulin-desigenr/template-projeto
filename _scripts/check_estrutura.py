#!/usr/bin/env python3
"""Gate estrutural: o repositório de inteligência está completo e datado?

Verifica:
  - arquivos e pastas obrigatórios existem
  - arquivos-chave têm as seções obrigatórias
  - ESTADO.md tem data e não está velho demais (padrão: 30 dias)
  - nenhum placeholder `<...>` sobrou nos arquivos que já deveriam estar preenchidos
  - `_arquivo/` tem o aviso de "não usar como instrução"

Uso: python3 _scripts/check_estrutura.py <raiz do projeto> [--dias 30] [--permitir-placeholders]
"""
import datetime as dt, os, re, sys

raiz = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
dias = int(sys.argv[sys.argv.index("--dias") + 1]) if "--dias" in sys.argv else 30
livre = "--permitir-placeholders" in sys.argv

OBRIGATORIOS = ["AGENTS.md", "ESTADO.md", "aprendizados.md", "_conhecimento/contexto.md",
                "_conhecimento/fontes-de-verdade.md", "_conhecimento/decisoes.md",
                "_padrao/criterios-de-aceite.md", "_workflow/processo.md", "_arquivo/README.md"]
SECOES = {
    "AGENTS.md": ["Regras ultra", "Papéis", "Capacidades", "Ordem de leitura", "Estrutura"],
    "ESTADO.md": ["Onde o projeto está", "Próximo passo"],
    "_conhecimento/fontes-de-verdade.md": ["|"],
    "_padrao/criterios-de-aceite.md": ["Gate", "Rubrica"],
    "_workflow/processo.md": ["GATE"],
}
falhas, avisos = [], []

for rel in OBRIGATORIOS:
    p = os.path.join(raiz, rel)
    if not os.path.exists(p): falhas.append(f"falta o arquivo obrigatório: {rel}")
    elif os.path.getsize(p) < 80: falhas.append(f"praticamente vazio: {rel}")

for rel, secs in SECOES.items():
    p = os.path.join(raiz, rel)
    if not os.path.exists(p): continue
    txt = open(p, encoding="utf-8").read()
    for s in secs:
        if s not in txt: falhas.append(f"{rel}: falta a seção/marcador \"{s}\"")

estado = os.path.join(raiz, "ESTADO.md")
if os.path.exists(estado):
    txt = open(estado, encoding="utf-8").read()
    m = re.search(r"(20\d{2})-(\d{2})-(\d{2})", txt)
    if not m:
        (avisos if livre else falhas).append("ESTADO.md: sem data no formato AAAA-MM-DD (ainda no placeholder?)")
    else:
        d = dt.date(*map(int, m.groups())); idade = (dt.date.today() - d).days
        if idade > dias: avisos.append(f"ESTADO.md desatualizado há {idade} dias (limite {dias})")

if not livre:
    for base, _, arqs in os.walk(raiz):
        if any(x in base for x in ("_arquivo", "_template", ".git")): continue
        for a in arqs:
            if not a.endswith(".md"): continue
            p = os.path.join(base, a)
            n = len(re.findall(r"<[^<>\n]{2,60}>", open(p, encoding="utf-8").read()))
            if n: avisos.append(f"{os.path.relpath(p, raiz)}: {n} placeholder(s) `<...>` por preencher")

arq = os.path.join(raiz, "_arquivo/README.md")
if os.path.exists(arq) and not re.search(r"n[ãa]o\s+usar\s+como\s+instru", open(arq, encoding="utf-8").read(), re.I):
    falhas.append("_arquivo/README.md: falta o aviso de que não serve como instrução")

for a in avisos: print("⚠️ " + a)
for f in falhas: print("✗ " + f)
print("✓ ESTRUTURA OK" if not falhas else f"✗ {len(falhas)} problema(s) estrutural(is)")
sys.exit(1 if falhas else 0)
