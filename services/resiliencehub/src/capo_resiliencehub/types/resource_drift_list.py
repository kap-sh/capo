"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ResourceDriftList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.resource_drift

ResourceDriftList: TypeAlias = list[
    "capo_resiliencehub.types.resource_drift.ResourceDrift"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceDriftList:
    import capo_resiliencehub.types.resource_drift

    out: ResourceDriftList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehub.types.resource_drift._deserialize_json(item))
    return out
