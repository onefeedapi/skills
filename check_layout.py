"""Compare canonical skills with legacy GitHub paths used by existing installs."""
from pathlib import Path
import json

root = Path(__file__).resolve().parent
source = root / "skills"
names = {p.parent.name for p in source.glob("*/SKILL.md")}
legacy = {p.parent.name for p in root.glob("*/SKILL.md")}
manifest = json.loads((root / ".claude-plugin/plugin.json").read_text())
if not names or names != legacy or sorted(manifest["skills"]) != sorted("./skills/" + n for n in names):
    raise SystemExit("Check legacy paths and Claude skill list")
def files(folder):
    return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts}
for name in names:
    if files(source / name) != files(root / name):
        raise SystemExit(f"Legacy copy differs for {name}")
print(len(names), "skill paths verified")
