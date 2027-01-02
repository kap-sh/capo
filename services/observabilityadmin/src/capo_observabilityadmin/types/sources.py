"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#Sources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.source

Sources: TypeAlias = list["capo_observabilityadmin.types.source.Source"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Sources:
    import capo_observabilityadmin.types.source

    out: Sources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_observabilityadmin.types.source._deserialize_json(item))
    return out
