"""Generated from Smithy shape ``com.amazonaws.qbusiness#Indices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.index

Indices: TypeAlias = list["capo_qbusiness.types.index.Index"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Indices:
    import capo_qbusiness.types.index

    out: Indices = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.index._deserialize_json(item))
    return out
