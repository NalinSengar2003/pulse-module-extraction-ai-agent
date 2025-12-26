# agent/extractor.py

from typing import List
from agent.module_definitions import Module


def extract_modules(text: str) -> List[Module]:
    modules = []

    lines = text.split("\n")
    for line in lines:
        line = line.strip()
        if not line:
            continue

        module = Module(
            name=line,
            description=f"Auto-extracted module for {line}",
            inputs=[],
            outputs=[]
        )
        modules.append(module)

    return modules