"""Generated from Smithy shape ``com.amazonaws.inspector2#CoveredResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.covered_resource

CoveredResources: TypeAlias = list[
    "capo_inspector2.types.covered_resource.CoveredResource"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> CoveredResources:
    import capo_inspector2.types.covered_resource

    out: CoveredResources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.covered_resource.deserialize_json(item))
    return out
