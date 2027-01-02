"""Generated from Smithy shape ``com.amazonaws.cloudtrail#AdvancedFieldSelectors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.advanced_field_selector

AdvancedFieldSelectors: TypeAlias = list[
    "capo_cloudtrail.types.advanced_field_selector.AdvancedFieldSelector"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AdvancedFieldSelectors) -> list:
    import capo_cloudtrail.types.advanced_field_selector

    out: list = []
    for item in value:
        out.append(
            capo_cloudtrail.types.advanced_field_selector._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AdvancedFieldSelectors:
    import capo_cloudtrail.types.advanced_field_selector

    out: AdvancedFieldSelectors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudtrail.types.advanced_field_selector._deserialize_aws_json_1_1(
                item
            )
        )
    return out
