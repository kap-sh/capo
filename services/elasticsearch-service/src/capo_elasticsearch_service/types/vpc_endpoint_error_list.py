"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#VpcEndpointErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.vpc_endpoint_error

VpcEndpointErrorList: TypeAlias = list[
    "capo_elasticsearch_service.types.vpc_endpoint_error.VpcEndpointError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VpcEndpointErrorList:
    import capo_elasticsearch_service.types.vpc_endpoint_error

    out: VpcEndpointErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.vpc_endpoint_error._deserialize_json(item)
        )
    return out
