"""Generated from Smithy shape ``com.amazonaws.guardduty#SharedBehaviors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.shared_behavior

SharedBehaviors: TypeAlias = list["capo_guardduty.types.shared_behavior.SharedBehavior"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SharedBehaviors:
    import capo_guardduty.types.shared_behavior

    out: SharedBehaviors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.shared_behavior._deserialize_json(item))
    return out
