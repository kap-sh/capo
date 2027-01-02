"""Generated from Smithy shape ``com.amazonaws.datazone#InventorySearchScope``."""

from typing import Literal, TypeAlias

InventorySearchScope: TypeAlias = Literal[
    "ASSET",
    "GLOSSARY",
    "GLOSSARY_TERM",
    "DATA_PRODUCT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: InventorySearchScope) -> str:
    return value
