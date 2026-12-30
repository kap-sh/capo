"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfRoute``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.route

__listOfRoute: TypeAlias = list["capo_medialive.types.route.Route"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> __listOfRoute:
    import capo_medialive.types.route

    out: __listOfRoute = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.route.deserialize_json(item))
    return out
