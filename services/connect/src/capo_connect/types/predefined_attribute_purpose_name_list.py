"""Generated from Smithy shape ``com.amazonaws.connect#PredefinedAttributePurposeNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.predefined_attribute_purpose_name

PredefinedAttributePurposeNameList: TypeAlias = list[
    "capo_connect.types.predefined_attribute_purpose_name.PredefinedAttributePurposeName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PredefinedAttributePurposeNameList) -> list:
    return list(value)


def _deserialize_json(data: list) -> PredefinedAttributePurposeNameList:
    return [item for item in data if item is not None]
