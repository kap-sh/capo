"""Generated from Smithy shape ``com.amazonaws.iot#PrincipalThingObjects``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.principal_thing_object

PrincipalThingObjects: TypeAlias = list[
    "capo_iot.types.principal_thing_object.PrincipalThingObject"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PrincipalThingObjects:
    import capo_iot.types.principal_thing_object

    out: PrincipalThingObjects = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.principal_thing_object._deserialize_json(item))
    return out
