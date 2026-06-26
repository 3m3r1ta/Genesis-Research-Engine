import json
from pathlib import Path
from jsonschema import validate

root = Path(__file__).resolve().parents[1]
schema = json.loads((root / "schemas" / "genesis-analysis.schema.json").read_text())
example = json.loads((root / "examples" / "example-analysis.json").read_text())
validate(example, schema)
print("Example analysis is valid.")
