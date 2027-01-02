"""Generated from Smithy shape ``com.amazonaws.pricing#AttributeNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pricing.types.string

AttributeNameList: TypeAlias = list["capo_pricing.types.string.String"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AttributeNameList:
    return [item for item in data if item is not None]
