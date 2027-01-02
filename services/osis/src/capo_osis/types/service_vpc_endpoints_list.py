"""Generated from Smithy shape ``com.amazonaws.osis#ServiceVpcEndpointsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_osis.types.service_vpc_endpoint

ServiceVpcEndpointsList: TypeAlias = list[
    "capo_osis.types.service_vpc_endpoint.ServiceVpcEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceVpcEndpointsList:
    import capo_osis.types.service_vpc_endpoint

    out: ServiceVpcEndpointsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_osis.types.service_vpc_endpoint._deserialize_json(item))
    return out
