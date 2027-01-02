"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ServiceTopologyEdgeSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.service_topology_edge_summary

ServiceTopologyEdgeSummaryList: TypeAlias = list[
    "capo_resiliencehubv2.types.service_topology_edge_summary.ServiceTopologyEdgeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceTopologyEdgeSummaryList:
    import capo_resiliencehubv2.types.service_topology_edge_summary

    out: ServiceTopologyEdgeSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehubv2.types.service_topology_edge_summary._deserialize_json(
                item
            )
        )
    return out
