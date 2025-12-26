# agent/module_definitions.py

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Module:
    name: str
    description: Optional[str] = None
    inputs: Optional[List[str]] = None
    outputs: Optional[List[str]] = None