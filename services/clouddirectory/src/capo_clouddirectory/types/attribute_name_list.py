"""Generated from Smithy shape ``com.amazonaws.clouddirectory#AttributeNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.attribute_name

AttributeNameList: TypeAlias = list[
    "capo_clouddirectory.types.attribute_name.AttributeName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttributeNameList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AttributeNameList:
    return [item for item in data if item is not None]
