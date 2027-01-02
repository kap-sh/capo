"""Generated from Smithy shape ``com.amazonaws.workdocs#DocumentVersionStatus``."""

from typing import Literal, TypeAlias

DocumentVersionStatus: TypeAlias = Literal["ACTIVE",]


# --- restJson1 ser/de ---
def _serialize_json(value: DocumentVersionStatus) -> str:
    return value
