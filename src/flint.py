import re
import operations.db as db

def execute(line: str):
    line = line.strip()
    
    if not line:
        return

    pattern = r'[^\s,]+(?:,\s*[^\s,]+)*|[^\s]+'
    operations: list = re.findall(pattern, line)
    
    if not operations:
        return

    op: str = operations[0]
    args: list = operations[1:]

    db.query(op, args)

with open("init.fl") as src:
    for line in src.readlines():
        if not line.startswith('--'):
            execute(line)
