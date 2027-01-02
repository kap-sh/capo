"""Generated from Smithy shape ``com.amazonaws.budgets#IdentityCenterAttributeValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_budgets.types.identity_center_attribute_value

IdentityCenterAttributeValueList: TypeAlias = list[
    "capo_budgets.types.identity_center_attribute_value.IdentityCenterAttributeValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IdentityCenterAttributeValueList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> IdentityCenterAttributeValueList:
    return [item for item in data if item is not None]
