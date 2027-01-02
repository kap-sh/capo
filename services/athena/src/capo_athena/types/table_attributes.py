"""Generated from Smithy shape ``com.amazonaws.athena#TableAttributes``."""

from typing import Literal, TypeAlias

"""<p>A table property that can be requested in the <code>AttributesToGet</code> parameter of <code>ListTableMetadata</code>.</p>"""
TableAttributes: TypeAlias = Literal[
    "NAME",
    "TABLE_TYPE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TableAttributes) -> str:
    return value
