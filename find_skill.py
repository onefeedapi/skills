"""Print one install command without installing, tracking or making requests."""
from pathlib import Path
import re
import sys

def index(root):
    for path in sorted(root.glob('skills/*/SKILL.md')):
        front = path.read_text(encoding='utf8').split('---',2)[1]
        name = path.parent.name
        if not re.fullmatch('[a-z0-9-]+',name) or not re.search('^name: *'+name+' *$',front,re.M):
            raise ValueError(name)
        yield name, re.search(r'^description: *(.+)$',front,re.M)[1].strip('"')

if __name__ == '__main__':
    terms = [s.lower() for s in sys.argv[1:]]
    for name, text in index(Path(__file__).parent):
        if all(t in (name+' '+text).lower() for t in terms):
            print(text+'\n  npx skills add onefeedapi/skills --skill '+name)
