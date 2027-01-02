"""Generated from Smithy shape ``com.amazonaws.inspector2#UsageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.usage

UsageList: TypeAlias = list["capo_inspector2.types.usage.Usage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UsageList:
    import capo_inspector2.types.usage

    out: UsageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.usage._deserialize_json(item))
    return out
