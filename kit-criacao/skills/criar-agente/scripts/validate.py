#!/usr/bin/env python3
"""Valida um plugin (pasta ou .zip) ou todos os plugins de um catálogo.
Uso: python3 scripts/validate.py <pasta-do-plugin | plugin.zip | raiz-do-catalogo>"""
import json, re, sys, tempfile, zipfile
from pathlib import Path

KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEGREDO = re.compile(r"AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|Bearer\s+(?!\$\{)[\w.\-]{12,}"
                     r"|(?i:password|senha|secret|token)\s*[\"']?\s*[:=]\s*[\"'](?!\$\{)[^\"'<\s]{8,}[\"']")
CAMPO = re.compile(r"<[a-zà-ú][^<>\n]*>", re.I)      # <campo> do template não preenchido
FUNCAO = re.compile(r"\b(CAST|SUBSTR|SUBSTRING|DATE_FORMAT|DATE|YEAR|MONTH|DATE_TRUNC\s*\(\s*'\w+'\s*,|DATE_PARSE)\s*\(?\s*(dt_\w+|\w*partic\w*)\b", re.I)
TEXTO = {".md", ".json", ".py", ".sql", ".yml", ".yaml", ".txt"}

def validar(p: Path) -> list[str]:
    erros, manifesto = [], p / ".devin-plugin" / "plugin.json"
    if not manifesto.is_file():
        return ["falta .devin-plugin/plugin.json na raiz (há uma pasta extra por fora?)"]
    try:
        dados = json.loads(manifesto.read_text(encoding="utf-8"))
        if not KEBAB.match(dados.get("name", "")):
            erros.append("plugin.json: 'name' ausente ou fora do padrão kebab-case")
    except json.JSONDecodeError as e:
        erros.append(f"plugin.json: JSON inválido ({e})")
    skills = {d.name for d in (p / "skills").glob("*") if d.is_dir()}
    for nome in sorted(skills):
        arq = p / "skills" / nome / "SKILL.md"
        if not arq.is_file():
            erros.append(f"skills/{nome}: falta SKILL.md"); continue
        txt = arq.read_text(encoding="utf-8")
        fm = re.match(r"---\n(.*?)\n---", txt, re.S)
        campos = dict(re.findall(r"^([\w-]+):\s*(.+)$", fm.group(1), re.M)) if fm else {}
        if campos.get("name", "").strip("\"' ") != nome:
            erros.append(f"skills/{nome}: 'name' do frontmatter diferente do nome da pasta")
        if not campos.get("description"):
            erros.append(f"skills/{nome}: falta 'description'")
    for arq in [*(p / "agents").glob("*.md"), *(p / "agents").glob("*/AGENT.md")]:
        nome = arq.stem if arq.stem != "AGENT" else arq.parent.name
        fm = re.match(r"---\n(.*?)\n---", arq.read_text(encoding="utf-8"), re.S)
        campos = dict(re.findall(r"^([\w-]+):[ \t]*(.+)$", fm.group(1), re.M)) if fm else {}
        if campos.get("name", "").strip("\"' ") != nome:
            erros.append(f"agents/{nome}: 'name' do frontmatter diferente do nome do arquivo")
        if not campos.get("description"):
            erros.append(f"agents/{nome}: falta 'description'")
    if (p / "hooks.json").is_file():
        try:
            json.loads((p / "hooks.json").read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            erros.append(f"hooks.json: JSON inválido ({e})")
    kbs, indice = list((p / "knowledge").glob("*.md")), p / "knowledge" / "INDICE.md"
    if kbs and not indice.is_file():
        erros.append("knowledge: falta INDICE.md")
    elif kbs:
        citados = indice.read_text(encoding="utf-8")
        erros += [f"knowledge/INDICE.md: não cita {k.name}" for k in kbs if k != indice and k.name not in citados]
    for f in p.rglob("*"):
        if not f.is_file() or f.suffix not in TEXTO: continue
        txt, rel = f.read_text(encoding="utf-8", errors="ignore"), f.relative_to(p)
        if SEGREDO.search(txt): erros.append(f"{rel}: possível credencial")
        if f.suffix == ".md" and not f.name.startswith("guia_"):   # o guia traz modelos com < > de propósito
            for sql in re.findall(r"```sql\n(.*?)```", txt, re.S):
                if re.search(r"SELECT\s+(\w+\.)?\*", sql, re.I): erros.append(f"{rel}: usa SELECT *")
                if not re.search(r"\bWHERE\b", sql, re.I): erros.append(f"{rel}: SQL sem WHERE")
                if FUNCAO.search(sql): erros.append(f"{rel}: função aplicada na coluna de partição")
                if re.search(r"CURRENT_TIMESTAMP|\bNOW\(", sql, re.I): erros.append(f"{rel}: horário atual no SQL")
            if m := CAMPO.search(txt.replace("<br/>", "")): erros.append(f"{rel}: campo por preencher {m.group(0)}")
            for ref in set(re.findall(r"knowledge/[\w-]+\.md", txt)):
                if not (p / ref).is_file(): erros.append(f"{rel}: cita {ref}, que não existe")
    return erros

def main() -> int:
    alvo = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    with tempfile.TemporaryDirectory() as tmp:
        if alvo.suffix == ".zip":
            zipfile.ZipFile(alvo).extractall(tmp); alvos = [Path(tmp)]
        elif (alvo / "plugins").is_dir():
            alvos = sorted(d for d in (alvo / "plugins").iterdir() if d.is_dir())
        else:
            alvos = [alvo]
        total = 0
        for a in alvos:
            erros = validar(a); total += len(erros)
            print(f"{'ERRO' if erros else 'OK  '} {a.name if a != Path(tmp) else alvo.name}")
            for e in erros: print(f"     - {e}")
    return 1 if total else 0

if __name__ == "__main__":
    sys.exit(main())
