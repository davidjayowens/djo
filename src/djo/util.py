from typing import Literal
from pathlib import Path
import re

class DocMD:
    def __init__(self,
                 fpath: str | Path):
        """
        Read a Python script's docstrings and produce a markdown document.
        """
        self.file = Path(fpath).resolve()


""" Get all imports
dependencies = []
for line in lines:
    stripped = line.strip()
    if re.match(r'^import \w+$', stripped):
        print('import _ match found')
        print(stripped)
        for pkg in re.findall(r'[,\s]+\w+', stripped):
            print(f'add: {pkg.strip()}')
            dependencies.append(pkg.strip())
    elif re.match(r'^from [\w\d\.]+ import (\w+|\*)$', stripped):
        print('from _ import _ match found')
        print(stripped)
        pkg = stripped.split(' ')[1].split('.')[0]
        print(f'add: {pkg.strip()}')
        dependencies.append(pkg.strip())
dependencies = list(sorted(set(dependencies)))
dependencies
"""