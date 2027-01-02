"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ChildResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.child_resource

ChildResourceList: TypeAlias = list[
    "capo_cleanrooms.types.child_resource.ChildResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChildResourceList:
    import capo_cleanrooms.types.child_resource

    out: ChildResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.child_resource._deserialize_json(item))
    return out
