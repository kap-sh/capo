"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RoutingScopeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.routing_scope

RoutingScopeList: TypeAlias = list["capo_mediaconnect.types.routing_scope.RoutingScope"]


# --- restJson1 ser/de ---
def _serialize_json(value: RoutingScopeList) -> list:
    import capo_mediaconnect.types.routing_scope

    out: list = []
    for item in value:
        out.append(capo_mediaconnect.types.routing_scope._serialize_json(item))
    return out
