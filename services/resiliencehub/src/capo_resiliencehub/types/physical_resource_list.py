"""Generated from Smithy shape ``com.amazonaws.resiliencehub#PhysicalResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.physical_resource

PhysicalResourceList: TypeAlias = list[
    "capo_resiliencehub.types.physical_resource.PhysicalResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PhysicalResourceList:
    import capo_resiliencehub.types.physical_resource

    out: PhysicalResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehub.types.physical_resource._deserialize_json(item))
    return out
