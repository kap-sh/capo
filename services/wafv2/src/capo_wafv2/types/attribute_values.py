"""Generated from Smithy shape ``com.amazonaws.wafv2#AttributeValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.attribute_value

AttributeValues: TypeAlias = list["capo_wafv2.types.attribute_value.AttributeValue"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AttributeValues) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> AttributeValues:
    return [item for item in data if item is not None]
