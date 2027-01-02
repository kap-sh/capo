"""Generated from Smithy shape ``com.amazonaws.iot#ActiveViolations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.active_violation

ActiveViolations: TypeAlias = list["capo_iot.types.active_violation.ActiveViolation"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ActiveViolations:
    import capo_iot.types.active_violation

    out: ActiveViolations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.active_violation._deserialize_json(item))
    return out
