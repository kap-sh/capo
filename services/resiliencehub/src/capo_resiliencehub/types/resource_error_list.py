"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ResourceErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.resource_error

ResourceErrorList: TypeAlias = list[
    "capo_resiliencehub.types.resource_error.ResourceError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceErrorList:
    import capo_resiliencehub.types.resource_error

    out: ResourceErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehub.types.resource_error._deserialize_json(item))
    return out
