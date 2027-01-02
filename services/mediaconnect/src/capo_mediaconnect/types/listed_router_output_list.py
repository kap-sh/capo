"""Generated from Smithy shape ``com.amazonaws.mediaconnect#ListedRouterOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.listed_router_output

ListedRouterOutputList: TypeAlias = list[
    "capo_mediaconnect.types.listed_router_output.ListedRouterOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListedRouterOutputList:
    import capo_mediaconnect.types.listed_router_output

    out: ListedRouterOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.listed_router_output._deserialize_json(item))
    return out
