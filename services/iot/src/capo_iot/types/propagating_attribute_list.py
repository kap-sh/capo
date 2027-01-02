"""Generated from Smithy shape ``com.amazonaws.iot#PropagatingAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.propagating_attribute

PropagatingAttributeList: TypeAlias = list[
    "capo_iot.types.propagating_attribute.PropagatingAttribute"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PropagatingAttributeList) -> list:
    import capo_iot.types.propagating_attribute

    out: list = []
    for item in value:
        out.append(capo_iot.types.propagating_attribute._serialize_json(item))
    return out


def _deserialize_json(data: list) -> PropagatingAttributeList:
    import capo_iot.types.propagating_attribute

    out: PropagatingAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.propagating_attribute._deserialize_json(item))
    return out
