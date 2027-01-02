"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#VpcEndpoints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.vpc_endpoint

VpcEndpoints: TypeAlias = list[
    "capo_elasticsearch_service.types.vpc_endpoint.VpcEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VpcEndpoints:
    import capo_elasticsearch_service.types.vpc_endpoint

    out: VpcEndpoints = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.vpc_endpoint._deserialize_json(item)
        )
    return out
