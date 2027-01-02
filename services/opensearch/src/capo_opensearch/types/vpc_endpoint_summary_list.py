"""Generated from Smithy shape ``com.amazonaws.opensearch#VpcEndpointSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.vpc_endpoint_summary

VpcEndpointSummaryList: TypeAlias = list[
    "capo_opensearch.types.vpc_endpoint_summary.VpcEndpointSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VpcEndpointSummaryList:
    import capo_opensearch.types.vpc_endpoint_summary

    out: VpcEndpointSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.vpc_endpoint_summary._deserialize_json(item))
    return out
