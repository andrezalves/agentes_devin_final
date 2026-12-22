#!/usr/bin/env python3
"""Gera o hooks.json a partir do guardrail_athena.py.
Uso: python3 gerar_hooks.py <pasta-do-plugin>"""
import json, sys
from pathlib import Path

codigo = (Path(__file__).parent / "guardrail_athena.py").read_text(encoding="utf-8")
if "'" in codigo:
    sys.exit("Remova as aspas simples do guardrail_athena.py: elas quebram o comando.")
destino = Path(sys.argv[1] if len(sys.argv) > 1 else ".") / "hooks.json"
gancho = {"PreToolUse": [{"matcher": "exec|mcp__.*",
                          "hooks": [{"type": "command", "command": f"python3 -c '{codigo}'", "timeout": 10}]}]}
destino.write_text(json.dumps(gancho, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Gerado: {destino}")
