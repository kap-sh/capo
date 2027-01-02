"""Generated from Smithy shape ``com.amazonaws.connect#RoutingProfileList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.routing_profile

RoutingProfileList: TypeAlias = list[
    "capo_connect.types.routing_profile.RoutingProfile"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoutingProfileList:
    import capo_connect.types.routing_profile

    out: RoutingProfileList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.routing_profile._deserialize_json(item))
    return out
