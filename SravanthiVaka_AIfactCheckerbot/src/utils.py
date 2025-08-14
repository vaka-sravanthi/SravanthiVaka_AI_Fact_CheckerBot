from typing import List, Dict
import re

def bullets_to_list(text: str) -> List[str]:
    items = []
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("-") or line.startswith("•"):
            items.append(line.lstrip("-• "))
    return items

def clamp(text: str, max_len: int = 3000) -> str:
    return text if len(text) <= max_len else text[: max_len - 3] + "..."

def unique_keep_order(seq):
    seen = set()
    out = []
    for x in seq:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out