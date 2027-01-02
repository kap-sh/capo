"""Generated from Smithy shape ``com.amazonaws.iot#ThingPrincipalObjects``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.thing_principal_object

ThingPrincipalObjects: TypeAlias = list[
    "capo_iot.types.thing_principal_object.ThingPrincipalObject"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThingPrincipalObjects:
    import capo_iot.types.thing_principal_object

    out: ThingPrincipalObjects = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.thing_principal_object._deserialize_json(item))
    return out
