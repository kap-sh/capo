"""Generated from Smithy shape ``com.amazonaws.notifications#Dimensions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.dimension

Dimensions: TypeAlias = list["capo_notifications.types.dimension.Dimension"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Dimensions:
    import capo_notifications.types.dimension

    out: Dimensions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_notifications.types.dimension._deserialize_json(item))
    return out
