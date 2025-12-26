# agent/utils.py

import json
from typing import List
from agent.module_definitions import Module


def read_text_file(file_path: str) -> str:
    """Read text content from a file"""
    with open(file_path, "r") as file:
        return file.read()


def save_modules_to_json(modules: List[Module], output_path: str):
    """Save extracted modules to a JSON file"""
    data = [
        {
            "name": module.name,
            "description": module.description,
            "inputs": module.inputs,
            "outputs": module.outputs,
        }
        for module in modules
    ]

    with open(output_path, "w") as f:
        json.dump(data, f, indent=2)