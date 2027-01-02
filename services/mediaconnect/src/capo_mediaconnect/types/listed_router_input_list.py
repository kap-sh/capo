"""Generated from Smithy shape ``com.amazonaws.mediaconnect#ListedRouterInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.listed_router_input

ListedRouterInputList: TypeAlias = list[
    "capo_mediaconnect.types.listed_router_input.ListedRouterInput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListedRouterInputList:
    import capo_mediaconnect.types.listed_router_input

    out: ListedRouterInputList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.listed_router_input._deserialize_json(item))
    return out
