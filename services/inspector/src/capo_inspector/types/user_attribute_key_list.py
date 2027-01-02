"""Generated from Smithy shape ``com.amazonaws.inspector#UserAttributeKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.attribute_key

UserAttributeKeyList: TypeAlias = list[
    "capo_inspector.types.attribute_key.AttributeKey"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UserAttributeKeyList) -> list:
    return list(value)
