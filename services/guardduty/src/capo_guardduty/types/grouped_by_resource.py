"""Generated from Smithy shape ``com.amazonaws.guardduty#GroupedByResource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.resource_statistics

GroupedByResource: TypeAlias = list[
    "capo_guardduty.types.resource_statistics.ResourceStatistics"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupedByResource:
    import capo_guardduty.types.resource_statistics

    out: GroupedByResource = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.resource_statistics._deserialize_json(item))
    return out
