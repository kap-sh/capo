"""Generated from Smithy shape ``com.amazonaws.pricing#AttributeValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pricing.types.attribute_value

AttributeValueList: TypeAlias = list[
    "capo_pricing.types.attribute_value.AttributeValue"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AttributeValueList:
    import capo_pricing.types.attribute_value

    out: AttributeValueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pricing.types.attribute_value._deserialize_aws_json_1_1(item))
    return out
