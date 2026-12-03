#!/usr/bin/env python3
"""Gate de frescor: nenhum derivado mais velho que a sua fonte.

Por que existe: a falha mais cara que vimos na prática foi o agente aprender com uma REFERÊNCIA VELHA
(o material aprovado tinha mudado, mas a cópia usada como exemplo não). Isso ensina o errado em silêncio.

Lê os pares fonte → derivado da tabela "Derivados" em `_conhecimento/fontes-de-verdade.md`:

| Derivado | Gerado a partir de | Regenerar com | Risco se ficar velho |
|---|---|---|---|
| `_trabalho/c1/saidas/resumo.md` | `_conhecimento/contexto.md` | `python3 ...` | ... |

Uso: python3 _scripts/check_frescor.py <raiz do projeto>
"""
import os, re, sys

raiz = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
tab = os.path.join(raiz, "_conhecimento/fontes-de-verdade.md")
if not os.path.exists(tab): sys.exit("✗ falta _conhecimento/fontes-de-verdade.md")

linhas = open(tab, encoding="utf-8").read().splitlines()
try: ini = next(i for i, l in enumerate(linhas) if l.strip().lower().startswith("## derivados"))
except StopIteration: sys.exit("✗ a tabela 'Derivados' não existe em fontes-de-verdade.md")

falhas = pares = 0
for l in linhas[ini:]:
    if not l.strip().startswith("|"): continue
    cols = [c.strip().strip("`") for c in l.strip().strip("|").split("|")]
    if len(cols) < 2 or cols[0].lower().startswith("derivado") or set(cols[0]) <= {"-", " "}: continue
    der, fon, como = cols[0], cols[1], (cols[2] if len(cols) > 2 else "?")
    if "<" in der or "<" in fon or not der or not fon: continue
    pares += 1
    pd, pf = os.path.join(raiz, der), os.path.join(raiz, fon)
    if not os.path.exists(pf): print(f"✗ fonte não existe: {fon}"); falhas += 1; continue
    if not os.path.exists(pd): print(f"✗ derivado não existe: {der} → regenerar: {como}"); falhas += 1; continue
    if os.path.getmtime(pd) < os.path.getmtime(pf):
        print(f"✗ DESATUALIZADO: {der} é mais velho que {fon} → regenerar: {como}"); falhas += 1
    else: print(f"✓ {der}")

if not pares: print("⚠️ nenhum par derivado→fonte declarado (preencha a tabela 'Derivados')")
print("✓ FRESCOR OK" if not falhas else f"✗ {falhas} derivado(s) desatualizado(s)")
sys.exit(1 if falhas else 0)
