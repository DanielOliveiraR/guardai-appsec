"""Small, read-only static scanner for selected Python security patterns."""

import json
import re
import sys
from pathlib import Path

RULES = [
    ("PY001", re.compile(r"(?i)\b(query|sql)\s*=.*\+|execute\s*\(\s*f[\"']"), "SQL construído por interpolação/concatenação", "Alto", "Use parâmetros separados do texto SQL."),
    ("PY002", re.compile(r"\b(eval|exec)\s*\("), "Execução dinâmica de expressão ou código", "Alto", "Remova a execução dinâmica ou use uma alternativa restrita."),
    ("PY003", re.compile(r"subprocess\.(run|Popen|call)\([^\n]*shell\s*=\s*True"), "Comando de shell com shell=True", "Médio", "Prefira argumentos em lista e valide entradas."),
    ("PY004", re.compile(r"\byaml\.load\s*\("), "Desserialização YAML potencialmente insegura", "Alto", "Use yaml.safe_load para dados não confiáveis."),
    ("PY005", re.compile(r"\bpickle\.loads?\s*\("), "Desserialização pickle de dados", "Alto", "Não desserialize pickle de origem não confiável."),
    ("PY006", re.compile(r"(?i)(api[_-]?key|secret|password)\s*=\s*[\"'][^\"']{6,}[\"']"), "Possível segredo definido no código", "Alto", "Remova o segredo e use um cofre/variável de ambiente; rotacione se for real."),
]
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__"}


def scan(root: Path) -> list[dict[str, object]]:
    findings = []
    for path in root.rglob("*.py"):
        if any(part in SKIP_DIRS for part in path.parts) or path.is_symlink():
            continue
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        for number, line in enumerate(lines, 1):
            for rule_id, pattern, title, severity, remediation in RULES:
                if pattern.search(line):
                    findings.append({
                        "rule": rule_id,
                        "file": str(path.relative_to(root)),
                        "line": number,
                        "finding": title,
                        "severity_hint": severity,
                        "recommendation": remediation,
                    })
    return findings


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Uso: python guardai_scan.py <pasta-local-autorizada>")
    root = Path(sys.argv[1]).expanduser().resolve()
    if not root.is_dir():
        raise SystemExit("Informe uma pasta existente para análise local.")
    print(json.dumps({"scope": str(root), "findings": scan(root)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
