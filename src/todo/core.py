from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List

DATA_FILE = Path.home() / ".todo.json"

@dataclass
class TodoItem:
    text: str
    done: bool = False

def load_items() -> List[TodoItem]:
    if not DATA_FILE.exists():
        return []
    
    try:
        raw_text = DATA_FILE.read_text(encoding="utf-8")
        data = json.loads(raw_text)
        return [TodoItem(**item) for item in data]
    except (json.JSONDecodeError, TypeError, ValueError):
        return []

def save_items(items: List[TodoItem]) -> None:
    data = [asdict(item) for item in items]     # -> list[dict]
    text = json.dumps(data, indent=2)           # -> JSON string

    tmp = DATA_FILE.with_suffix(".json.tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(DATA_FILE)

def list_items() -> List[TodoItem]:
    return load_items()

todo_list = []

def display():
    if not todo_list:
        print("Todo list is empty :)")
    else:
        for i, item in enumerate(todo_list):
            print(i, item)


def add(text: str) -> None:
    items = load_items()
    items.append(TodoItem(text=text))
    save_items(items)

def remove(index: int) -> TodoItem:
    items = load_items()
    removed = items.pop(index)
    save_items(items)
    return removed

def check(index: int) -> TodoItem:
    items = load_items()
    items[index].done = True
    save_items(items)
    return items[index]

def uncheck(index: int) -> TodoItem:
    items = load_items()
    items[index].done = False
    save_items(items)
    return items[index]