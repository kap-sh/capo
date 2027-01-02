"""Generated from Smithy shape ``com.amazonaws.guardduty#UsageFeatureResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.usage_feature_result

UsageFeatureResultList: TypeAlias = list[
    "capo_guardduty.types.usage_feature_result.UsageFeatureResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UsageFeatureResultList:
    import capo_guardduty.types.usage_feature_result

    out: UsageFeatureResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.usage_feature_result._deserialize_json(item))
    return out
