"""Generated from Smithy shape ``com.amazonaws.qbusiness#Documents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.document

Documents: TypeAlias = list["capo_qbusiness.types.document.Document"]


# --- restJson1 ser/de ---
def _serialize_json(value: Documents) -> list:
    import capo_qbusiness.types.document

    out: list = []
    for item in value:
        out.append(capo_qbusiness.types.document._serialize_json(item))
    return out
