"""Generated from Smithy shape ``com.amazonaws.ram#AssociatedSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.associated_source

AssociatedSourceList: TypeAlias = list[
    "capo_ram.types.associated_source.AssociatedSource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociatedSourceList:
    import capo_ram.types.associated_source

    out: AssociatedSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ram.types.associated_source._deserialize_json(item))
    return out
