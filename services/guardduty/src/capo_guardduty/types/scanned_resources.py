"""Generated from Smithy shape ``com.amazonaws.guardduty#ScannedResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.scanned_resource

ScannedResources: TypeAlias = list[
    "capo_guardduty.types.scanned_resource.ScannedResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ScannedResources:
    import capo_guardduty.types.scanned_resource

    out: ScannedResources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.scanned_resource._deserialize_json(item))
    return out
