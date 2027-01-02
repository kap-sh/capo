"""Generated from Smithy shape ``com.amazonaws.iot#ThingTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.thing_type_definition

ThingTypeList: TypeAlias = list[
    "capo_iot.types.thing_type_definition.ThingTypeDefinition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThingTypeList:
    import capo_iot.types.thing_type_definition

    out: ThingTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.thing_type_definition._deserialize_json(item))
    return out
