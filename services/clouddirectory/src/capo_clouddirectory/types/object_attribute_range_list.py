"""Generated from Smithy shape ``com.amazonaws.clouddirectory#ObjectAttributeRangeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.object_attribute_range

ObjectAttributeRangeList: TypeAlias = list[
    "capo_clouddirectory.types.object_attribute_range.ObjectAttributeRange"
]


# --- restJson1 ser/de ---
def serialize_json(value: ObjectAttributeRangeList) -> list:
    import capo_clouddirectory.types.object_attribute_range

    out: list = []
    for item in value:
        out.append(
            capo_clouddirectory.types.object_attribute_range.serialize_json(item)
        )
    return out
