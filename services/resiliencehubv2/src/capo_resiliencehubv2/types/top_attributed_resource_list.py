"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TopAttributedResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.attributed_resource

TopAttributedResourceList: TypeAlias = list[
    "capo_resiliencehubv2.types.attributed_resource.AttributedResource"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TopAttributedResourceList:
    import capo_resiliencehubv2.types.attributed_resource

    out: TopAttributedResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehubv2.types.attributed_resource.deserialize_json(item)
        )
    return out
