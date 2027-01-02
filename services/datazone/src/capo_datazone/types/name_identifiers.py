"""Generated from Smithy shape ``com.amazonaws.datazone#NameIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.name_identifier

NameIdentifiers: TypeAlias = list["capo_datazone.types.name_identifier.NameIdentifier"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NameIdentifiers:
    import capo_datazone.types.name_identifier

    out: NameIdentifiers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.name_identifier._deserialize_json(item))
    return out
