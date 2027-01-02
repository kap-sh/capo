"""Generated from Smithy shape ``com.amazonaws.resiliencehub#UnsupportedResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.unsupported_resource

UnsupportedResourceList: TypeAlias = list[
    "capo_resiliencehub.types.unsupported_resource.UnsupportedResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnsupportedResourceList:
    import capo_resiliencehub.types.unsupported_resource

    out: UnsupportedResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehub.types.unsupported_resource._deserialize_json(item)
        )
    return out
