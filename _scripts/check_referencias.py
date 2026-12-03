#!/usr/bin/env python3
"""Gate de referências: todo caminho citado nos documentos existe de verdade.

Um agente novo navega pelos caminhos citados. Caminho quebrado = ele para ou inventa.
Uma nota de projeto pode declarar `raiz: <caminho do projeto>` no cabeçalho — aí os caminhos
relativos dela são conferidos contra essa raiz, não contra este repositório.

Verifica caminhos em `crase` e links markdown relativos. Ignora URLs, placeholders `<...>`,
`_arquivo/`, `_templates/` e `_testes/`.

Uso: python3 _scripts/check_referencias.py <raiz do projeto>
"""
import os, re, sys

raiz = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
PAT_CRASE = re.compile(r"`([^`\n]+)`")
PAT_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
EXT = (".md", ".py", ".js", ".css", ".json", ".sh", ".docx", ".csv", ".png", ".html", ".txt", ".yml", ".yaml")
falhas = 0

def parece_caminho(s):
    s = s.strip()
    if not s or s.startswith(("http", "#", "<", "@")) or "<" in s: return False
    if s.startswith(".") and "/" not in s: return False   # `.md`, `.json`: extensão, não caminho
    if s.endswith("/"): return True
    return s.endswith(EXT) and " " not in s.split("/")[-1][:1]

PAT_RAIZ = re.compile(r"^raiz:\s*(.+?)\s*$", re.M)

def raiz_do_projeto(txt):
    """Nota de projeto pode declarar `raiz:` no cabeçalho: os caminhos relativos valem contra ela."""
    if not txt.startswith("---"): return None
    fim = txt.find("\n---", 3)
    if fim == -1: return None
    m = PAT_RAIZ.search(txt[3:fim])
    if not m: return None
    r = os.path.expanduser(m.group(1).strip().strip("`\"'"))
    return r if os.path.isdir(r) else "__INVALIDA__:" + r

for base, dirs, arqs in os.walk(raiz):
    dirs[:] = [d for d in dirs if d not in ("_arquivo", "_templates", "_testes", ".git", "node_modules")]
    for a in arqs:
        if not a.endswith(".md"): continue
        p = os.path.join(base, a); rel = os.path.relpath(p, raiz)
        txt = open(p, encoding="utf-8").read()
        rp = raiz_do_projeto(txt)
        if rp and rp.startswith("__INVALIDA__:"):
            print(f"✗ {rel}: `raiz` declarada não existe → {rp.split(':',1)[1]}"); falhas += 1; rp = None
        for cand in set(PAT_CRASE.findall(txt)) | set(PAT_LINK.findall(txt)):
            c = cand.strip().split(" ")[0]
            if not parece_caminho(c): continue
            if c.startswith("~") or c.startswith("/"):        # caminho absoluto: confere de verdade
                if not os.path.exists(os.path.expanduser(c)):
                    print(f"✗ {rel}: caminho absoluto não existe → {c}"); falhas += 1
                continue
            alvos = [os.path.join(raiz, c), os.path.join(base, c), os.path.join(raiz, c.lstrip("/"))]
            if rp: alvos.append(os.path.join(rp, c))               # ficha de projeto cita a árvore do projeto
            if "/" not in c:                      # citado só pelo nome: vale se existir em algum lugar do projeto
                alvos += [os.path.join(b2, c) for b2, _, a2 in os.walk(raiz) if c in a2]
            if not any(os.path.exists(t) for t in alvos):
                print(f"✗ {rel}: caminho citado não existe → {c}"); falhas += 1

print("✓ REFERÊNCIAS OK" if not falhas else f"✗ {falhas} referência(s) quebrada(s)")
sys.exit(1 if falhas else 0)
