"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ContextKeySelectors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.context_key_selector

ContextKeySelectors: TypeAlias = list[
    "capo_cloudtrail.types.context_key_selector.ContextKeySelector"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContextKeySelectors) -> list:
    import capo_cloudtrail.types.context_key_selector

    out: list = []
    for item in value:
        out.append(
            capo_cloudtrail.types.context_key_selector._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ContextKeySelectors:
    import capo_cloudtrail.types.context_key_selector

    out: ContextKeySelectors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudtrail.types.context_key_selector._deserialize_aws_json_1_1(item)
        )
    return out
