"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListServiceTopologyEdgesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.service_topology_edge_summary_list


class ListServiceTopologyEdgesResponse(TypedDict, closed=True):
    service_topology_edge_summaries: NotRequired[
        "capo_resiliencehubv2.types.service_topology_edge_summary_list.ServiceTopologyEdgeSummaryList"
    ]
    """<p>The list of service topology edge summaries.</p>"""
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListServiceTopologyEdgesResponse:
    out: ListServiceTopologyEdgesResponse = {}  # type: ignore[typeddict-item]
    if data.get("serviceTopologyEdgeSummaries") is not None:
        import capo_resiliencehubv2.types.service_topology_edge_summary_list

        out["service_topology_edge_summaries"] = (
            capo_resiliencehubv2.types.service_topology_edge_summary_list._deserialize_json(
                data["serviceTopologyEdgeSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
