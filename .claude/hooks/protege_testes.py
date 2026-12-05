"""Hook PreToolUse: bloqueia edições em tests/ durante a implementação.

Para ativar, registre em .claude/settings.json:

  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python \"$CLAUDE_PROJECT_DIR/.claude/hooks/protege_testes.py\""
          }
        ]
      }
    ]
  }

Desative (ou remova o registro) quando o agente precisar escrever testes.
"""

import json
import sys

sys.stderr.reconfigure(encoding="utf-8")
dados = json.load(sys.stdin)
caminho = dados.get("tool_input", {}).get("file_path", "").replace("\\", "/")

if "/tests/" in caminho or caminho.startswith("tests/"):
    print("Edição em tests/ bloqueada durante a implementação.", file=sys.stderr)
    sys.exit(2)
