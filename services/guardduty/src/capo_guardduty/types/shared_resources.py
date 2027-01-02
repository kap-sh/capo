"""Generated from Smithy shape ``com.amazonaws.guardduty#SharedResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.shared_resource

SharedResources: TypeAlias = list["capo_guardduty.types.shared_resource.SharedResource"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SharedResources:
    import capo_guardduty.types.shared_resource

    out: SharedResources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.shared_resource._deserialize_json(item))
    return out
