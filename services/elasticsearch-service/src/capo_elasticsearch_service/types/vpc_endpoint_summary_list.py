"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#VpcEndpointSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.vpc_endpoint_summary

VpcEndpointSummaryList: TypeAlias = list[
    "capo_elasticsearch_service.types.vpc_endpoint_summary.VpcEndpointSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VpcEndpointSummaryList:
    import capo_elasticsearch_service.types.vpc_endpoint_summary

    out: VpcEndpointSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.vpc_endpoint_summary._deserialize_json(
                item
            )
        )
    return out
