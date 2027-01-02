"""Generated from Smithy shape ``com.amazonaws.sesv2#MultiRegionEndpoints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.multi_region_endpoint

MultiRegionEndpoints: TypeAlias = list[
    "capo_sesv2.types.multi_region_endpoint.MultiRegionEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MultiRegionEndpoints:
    import capo_sesv2.types.multi_region_endpoint

    out: MultiRegionEndpoints = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.multi_region_endpoint._deserialize_json(item))
    return out
