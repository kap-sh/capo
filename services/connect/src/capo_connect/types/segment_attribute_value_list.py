"""Generated from Smithy shape ``com.amazonaws.connect#SegmentAttributeValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.segment_attribute_value

SegmentAttributeValueList: TypeAlias = list[
    "capo_connect.types.segment_attribute_value.SegmentAttributeValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SegmentAttributeValueList) -> list:
    import capo_connect.types.segment_attribute_value

    out: list = []
    for item in value:
        out.append(capo_connect.types.segment_attribute_value._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SegmentAttributeValueList:
    import capo_connect.types.segment_attribute_value

    out: SegmentAttributeValueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.segment_attribute_value._deserialize_json(item))
    return out
