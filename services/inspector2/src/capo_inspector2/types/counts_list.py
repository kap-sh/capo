"""Generated from Smithy shape ``com.amazonaws.inspector2#CountsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.counts

CountsList: TypeAlias = list["capo_inspector2.types.counts.Counts"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CountsList:
    import capo_inspector2.types.counts

    out: CountsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.counts._deserialize_json(item))
    return out
