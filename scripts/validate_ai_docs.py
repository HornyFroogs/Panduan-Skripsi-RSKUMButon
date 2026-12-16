#!/usr/bin/env python3
"""Validate AI documentation YAML and referenced repository paths."""
from pathlib import Path
import sys
try:
    import yaml
except ImportError:
    print("Install dependency: python -m pip install PyYAML")
    sys.exit(2)
ROOT = Path(__file__).resolve().parents[1]
errors = []
def load(path):
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{path.relative_to(ROOT)}: YAML parse error: {exc}")
        return None
index = load(ROOT / "ai/SOURCE-INDEX.yaml")
if not isinstance(index, dict) or not isinstance(index.get("sources"), list):
    errors.append("SOURCE-INDEX must contain a sources list")
else:
    ids = set()
    for item in index["sources"]:
        if not isinstance(item, dict) or not item.get("id") or not item.get("path"):
            errors.append("Each source needs id and path")
            continue
        if item["id"] in ids:
            errors.append(f"Duplicate source id: {item['id']}")
        ids.add(item["id"])
        if not (ROOT / item["path"]).exists():
            errors.append(f"Missing source path: {item['path']}")
rule_ids = set()
for path in sorted((ROOT / "ai/rules").glob("*.yaml")):
    data = load(path)
    if not isinstance(data, dict):
        errors.append(f"{path.relative_to(ROOT)} must be a YAML mapping")
        continue
    for rule in data.get("rules", []):
        if not isinstance(rule, dict) or not rule.get("id"):
            errors.append(f"{path.relative_to(ROOT)}: rule missing id")
            continue
        if rule["id"] in rule_ids:
            errors.append(f"Duplicate rule id: {rule['id']}")
        rule_ids.add(rule["id"])
        for source in rule.get("sources", []):
            if not (ROOT / source).exists():
                errors.append(f"Missing rule source: {source}")
if errors:
    print("Validation failed:")
    print("\n".join(f"- {e}" for e in errors))
    sys.exit(1)
print(f"Validation passed: {len(ids)} sources and {len(rule_ids)} rules.")
