"""Generated from Smithy shape ``com.amazonaws.guardduty#Containers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.container

Containers: TypeAlias = list["capo_guardduty.types.container.Container"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Containers:
    import capo_guardduty.types.container

    out: Containers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.container._deserialize_json(item))
    return out
