"""Generated from Smithy shape ``com.amazonaws.neptunegraph#BlankNodeHandling``."""

from typing import Literal, TypeAlias

BlankNodeHandling: TypeAlias = Literal["convertToIri",]


# --- restJson1 ser/de ---
def _serialize_json(value: BlankNodeHandling) -> str:
    return value
