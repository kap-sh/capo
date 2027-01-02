"""Generated from Smithy shape ``com.amazonaws.deadline#AcquiredLimits``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.acquired_limit

AcquiredLimits: TypeAlias = list["capo_deadline.types.acquired_limit.AcquiredLimit"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AcquiredLimits:
    import capo_deadline.types.acquired_limit

    out: AcquiredLimits = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.acquired_limit._deserialize_json(item))
    return out
