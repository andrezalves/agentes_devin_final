# Guardrail do Athena: roda antes de cada ferramenta e barra consulta fora das regras (saida 2 = bloqueia).
# Edite as listas abaixo e rode gerar_hooks.py. Nao use aspas simples neste arquivo.
import json, re, sys
WORKGROUPS = {"wg-agentes"}          # so age nestes Workgroups, para nao atrapalhar outras pessoas do Workspace
FERRAMENTAS_MCP = set()              # ex.: {"mcp__athena__executar"}, se a consulta for por MCP
PII = ["cpf", "cnpj", "nome_cliente", "email", "telefone", "celular", "endereco", "num_conta", "num_cartao"]
PARTICAO = r"(?:dt_\w+|\w*partic\w*)"

def barrar(motivo):
    print("GUARDRAIL: " + motivo + " Corrija a consulta; nao tente contornar.", file=sys.stderr)
    sys.exit(2)

def conferir(sql):
    s = re.sub(r"--[^\n]*|/\*.*?\*/", " ", sql, flags=re.S)
    if re.search(r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|MERGE|UNLOAD|TRUNCATE|MSCK|OPTIMIZE|VACUUM|GRANT)\b", s, re.I):
        barrar("so e permitido consultar (SELECT ou WITH).")
    if re.match(r"[\s\x22\x27]*(SHOW|DESCRIBE)\b", s, re.I):
        return
    if re.search(r"(SELECT|,)\s*(\w+\.)?\*", s, re.I):
        barrar("liste as colunas em vez de usar SELECT *.")
    achou = [c for c in PII if re.search(r"\b\w*" + c + r"\w*\b", s, re.I)]
    if achou:
        barrar("ha coluna de dado pessoal: " + ", ".join(achou) + ".")
    if re.search(r"\b(CAST|SUBSTR|SUBSTRING|DATE_FORMAT|DATE|YEAR|MONTH|DATE_PARSE)\s*\(\s*(\w+\.)?" + PARTICAO, s, re.I):
        barrar("nao aplique funcao na coluna de particao.")
    if not re.search(r"\bWHERE\b.*\b" + PARTICAO + r"\s*(=|>=?|<=?|IN\b|BETWEEN\b)", s, re.I | re.S):
        barrar("falta filtro direto na particao.")

evento = json.load(sys.stdin)
dados, ferramenta = evento.get("tool_input") or {}, evento.get("tool_name", "")
if ferramenta in FERRAMENTAS_MCP:
    conferir(" ".join(str(v) for v in dados.values()))
elif "start-query-execution" in str(dados.get("command", "")):
    cmd = str(dados["command"])
    grupo = re.search(r"--work-group[= ]+[\x22\x27]?([\w.-]+)", cmd)
    if grupo and grupo[1] in WORKGROUPS:
        arquivo = re.search(r"--query-string[= ]+[\x22\x27]?file://([^\s\x22\x27]+)", cmd)
        try:
            sql = open(arquivo[1], encoding="utf-8").read() if arquivo else cmd.split("--query-string", 1)[1]
        except (OSError, IndexError):
            barrar("nao consegui ler a consulta para conferir.")
        conferir(re.split(r"\s--(?=[a-z])", sql)[0] if not arquivo else sql)
