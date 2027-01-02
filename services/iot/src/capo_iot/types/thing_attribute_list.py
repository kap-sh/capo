"""Generated from Smithy shape ``com.amazonaws.iot#ThingAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.thing_attribute

ThingAttributeList: TypeAlias = list["capo_iot.types.thing_attribute.ThingAttribute"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThingAttributeList:
    import capo_iot.types.thing_attribute

    out: ThingAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.thing_attribute._deserialize_json(item))
    return out
