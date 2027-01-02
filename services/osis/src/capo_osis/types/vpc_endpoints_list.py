"""Generated from Smithy shape ``com.amazonaws.osis#VpcEndpointsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_osis.types.vpc_endpoint

VpcEndpointsList: TypeAlias = list["capo_osis.types.vpc_endpoint.VpcEndpoint"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VpcEndpointsList:
    import capo_osis.types.vpc_endpoint

    out: VpcEndpointsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_osis.types.vpc_endpoint._deserialize_json(item))
    return out
