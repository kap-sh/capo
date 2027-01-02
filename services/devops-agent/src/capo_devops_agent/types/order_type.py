"""Generated from Smithy shape ``com.amazonaws.devopsagent#OrderType``."""

from typing import Literal, TypeAlias

"""<p>Sort order options for journal operations</p>"""
OrderType: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OrderType) -> str:
    return value
