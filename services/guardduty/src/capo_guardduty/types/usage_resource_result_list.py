"""Generated from Smithy shape ``com.amazonaws.guardduty#UsageResourceResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.usage_resource_result

UsageResourceResultList: TypeAlias = list[
    "capo_guardduty.types.usage_resource_result.UsageResourceResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UsageResourceResultList:
    import capo_guardduty.types.usage_resource_result

    out: UsageResourceResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.usage_resource_result._deserialize_json(item))
    return out
