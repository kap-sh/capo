"""Generated from Smithy shape ``com.amazonaws.opensearch#VpcEndpointErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.vpc_endpoint_error

VpcEndpointErrorList: TypeAlias = list[
    "capo_opensearch.types.vpc_endpoint_error.VpcEndpointError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VpcEndpointErrorList:
    import capo_opensearch.types.vpc_endpoint_error

    out: VpcEndpointErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.vpc_endpoint_error._deserialize_json(item))
    return out
