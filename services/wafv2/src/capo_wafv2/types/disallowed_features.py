"""Generated from Smithy shape ``com.amazonaws.wafv2#DisallowedFeatures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.disallowed_feature

DisallowedFeatures: TypeAlias = list[
    "capo_wafv2.types.disallowed_feature.DisallowedFeature"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DisallowedFeatures:
    import capo_wafv2.types.disallowed_feature

    out: DisallowedFeatures = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.disallowed_feature._deserialize_aws_json_1_1(item))
    return out
